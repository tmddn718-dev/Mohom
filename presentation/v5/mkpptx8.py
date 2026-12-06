# v8.html 의 레이아웃을 그대로 읽어 편집 가능한 PPTX 로 변환 (텍스트=텍스트상자, 화면=그림)
# 실행: python3 mkpptx.py [출력.pptx]   (필요: Chrome, python-pptx)
import json, os, re, subprocess, sys, urllib.parse
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_AUTO_SIZE, PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

D = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else f'{D}/v8.pptx'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
PX = 6350  # 1920px = 12192000 EMU
FONT = 'Pretendard'

JS = r"""
<script>
window.addEventListener('load',()=>setTimeout(()=>{
const rgba=c=>{const m=c.match(/[\d.]+/g).map(Number);return{r:m[0],g:m[1],b:m[2],a:m.length>3?m[3]:1}};
const num=v=>parseFloat(v)||0;
const res=[];
document.querySelectorAll('section.slide').forEach(sl=>{
 const R=sl.getBoundingClientRect(), items=[];
 const rel=(x,y)=>[x-R.left,y-R.top];
 const rect=(x,y,w,h,fill,line,lw,rad,rtype)=>items.push({t:'rect',x:x-R.left,y:y-R.top,w,h,fill,line,lw,rad,rtype});
 function shape(el,cs,b){
  const bg=rgba(cs.backgroundColor);
  const bw={t:num(cs.borderTopWidth),r:num(cs.borderRightWidth),b:num(cs.borderBottomWidth),l:num(cs.borderLeftWidth)};
  const bc={t:cs.borderTopColor,r:cs.borderRightColor,b:cs.borderBottomColor,l:cs.borderLeftColor};
  const rad=num(cs.borderTopLeftRadius);
  const same=bw.t>0&&bw.t===bw.r&&bw.t===bw.b&&bw.t===bw.l&&cs.borderTopStyle!=='none';
  if(bg.a>0||same){
    rect(b.left,b.top,b.width,b.height,bg.a>0?bg:null,same?rgba(bc.t):null,same?bw.t:0,rad,'rr');
  }
  if(!same){
    if(bw.t>0&&cs.borderTopStyle!=='none')rect(b.left,b.top,b.width,bw.t,rgba(bc.t));
    if(bw.b>0&&cs.borderBottomStyle!=='none')rect(b.left,b.bottom-bw.b,b.width,bw.b,rgba(bc.b));
    if(bw.l>0&&cs.borderLeftStyle!=='none')rect(b.left,b.top,bw.l,b.height,rgba(bc.l));
    if(bw.r>0&&cs.borderRightStyle!=='none')rect(b.right-bw.r,b.top,bw.r,b.height,rgba(bc.r));
  }
 }
 function img(el,cs,b){
  const nw=el.naturalWidth,nh=el.naturalHeight;
  let d={x:b.left,y:b.top,w:b.width,h:b.height};
  if(cs.objectFit==='cover'){
   const sc=Math.max(b.width/nw,b.height/nh),dw=nw*sc,dh=nh*sc,p=cs.objectPosition.split(' ');
   d={x:b.left+(b.width-dw)*num(p[0])/100,y:b.top+(b.height-dh)*num(p[1])/100,w:dw,h:dh};
  }
  let c={l:b.left,t:b.top,r:b.right,b:b.bottom},rad=[0,0,0,0];
  for(let a=el.parentElement;a&&a!==sl;a=a.parentElement){
   const acs=getComputedStyle(a);
   if(acs.overflow==='hidden'){
    const ab=a.getBoundingClientRect();
    const il=ab.left+num(acs.borderLeftWidth),it=ab.top+num(acs.borderTopWidth),ir=ab.right-num(acs.borderRightWidth),ib=ab.bottom-num(acs.borderBottomWidth);
    c={l:Math.max(c.l,il),t:Math.max(c.t,it),r:Math.min(c.r,ir),b:Math.min(c.b,ib)};
    const bwid=num(acs.borderTopWidth);
    rad=[num(acs.borderTopLeftRadius),num(acs.borderTopRightRadius),num(acs.borderBottomRightRadius),num(acs.borderBottomLeftRadius)].map(v=>Math.max(0,v-bwid));
   }
  }
  const v={l:Math.max(c.l,d.x),t:Math.max(c.t,d.y),r:Math.min(c.r,d.x+d.w),b:Math.min(c.b,d.y+d.h)};
  items.push({t:'img',src:el.src,x:v.l-R.left,y:v.t-R.top,w:v.r-v.l,h:v.b-v.t,
   cl:(v.l-d.x)/d.w,ct:(v.t-d.y)/d.h,cr:(d.x+d.w-v.r)/d.w,cb:(d.y+d.h-v.b)/d.h,rad});
 }
 function hasInline(el){
  for(const n of el.childNodes){
   if(n.nodeType===3&&n.textContent.trim())return true;
   if(n.nodeType===1&&n.tagName!=='BR'&&getComputedStyle(n).display==='inline'&&n.textContent.trim())return true;
  }return false;
 }
 function text(el,cs,b){
  const lines=[];let last=null,cur=null;
  const rg=document.createRange();
  const href=(el.closest('a[href]')||{}).href||null;
  function addChar(ch,rc,st){
   if(!cur||(last!==null&&Math.abs(rc.top-last)>rc.height*0.5)){cur={runs:[],left:rc.left,right:rc.right,cy:rc.top+rc.height/2,size:st.size};lines.push(cur)}
   last=rc.top;cur.right=Math.max(cur.right,rc.right);cur.size=Math.max(cur.size,st.size);
   const r=cur.runs[cur.runs.length-1];
   if(r&&r.size===st.size&&r.bold===st.bold&&r.color===st.color)r.text+=ch;else cur.runs.push({text:ch,size:st.size,bold:st.bold,color:st.color});
  }
  function walkT(node){
   if(node.nodeType===3){
    const pcs=getComputedStyle(node.parentElement);
    const st={size:num(pcs.fontSize),bold:num(pcs.fontWeight)>=600,color:pcs.color};
    const s=node.textContent;
    for(let i=0;i<s.length;i++){
     rg.setStart(node,i);rg.setEnd(node,i+1);const rs=rg.getClientRects();
     if(!rs.length)continue;const rc=rs[0];
     if(/\s/.test(s[i])&&rc.width===0)continue;
     addChar(s[i],rc,st);
    }
   }else if(node.nodeType===1){
    if(node.tagName==='BR'){last=null;cur=null;return}
    if(node!==el&&getComputedStyle(node).display!=='inline')return;
    node.childNodes.forEach(walkT);
   }
  }
  el.childNodes.forEach(walkT);
  if(!lines.length)return;
  lines.forEach(l=>{ // 줄 앞뒤 공백 정리
   while(l.runs.length&&/^\s*$/.test(l.runs[l.runs.length-1].text))l.runs.pop();
   if(l.runs.length){l.runs[0].text=l.runs[0].text.replace(/^\s+/,'');const q=l.runs[l.runs.length-1];q.text=q.text.replace(/\s+$/,'')}
  });
  const ls=lines.filter(l=>l.runs.length);if(!ls.length)return;
  let lh=cs.lineHeight==='normal'?num(cs.fontSize)*1.2:num(cs.lineHeight);
  if(ls.length>1)lh=Math.abs(ls[1].cy-ls[0].cy)||lh;
  const left=Math.min(...ls.map(l=>l.left)),right=Math.max(...ls.map(l=>l.right));
  items.push({t:'text',x:left-R.left,y:ls[0].cy-lh/2-R.top,w:right-left,h:lh*ls.length,lh,
   lines:ls.map(l=>l.runs.map(r=>({text:r.text,size:r.size,bold:r.bold,color:rgba(r.color)}))),href,
   align:(cs.textAlign==='center'?'c':'l')});
 }
 function walk(el){
  const cs=getComputedStyle(el);
  if(cs.display==='none'||cs.visibility==='hidden')return;
  const b=el.getBoundingClientRect();
  if(el.tagName==='IMG'){img(el,cs,b);return}
  if(el.id==='qr'){items.push({t:'qr',x:b.left-R.left,y:b.top-R.top,w:b.width,h:b.height});return}
  if(el.tagName==='svg'||el.tagName==='SVG'||el.closest('svg'))return;
  if(el!==sl)shape(el,cs,b);
  if(cs.display!=='inline'&&hasInline(el))text(el,cs,b);
  [...el.children].map((c,i)=>[parseInt(getComputedStyle(c).zIndex)||0,i,c]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).forEach(a=>{
   const c=a[2];if(getComputedStyle(c).display==='inline'&&c.tagName!=='IMG')return;walk(c)});
 }
 walk(sl);res.push(items);
});
const q=document.querySelector('#qr svg');
const pre=document.createElement('pre');pre.id='res';
pre.textContent=JSON.stringify({slides:res,qr:q?q.outerHTML:null});document.body.appendChild(pre);
},3500));
</script></body>
"""


def extract():
    html = open(f'{D}/v8.html', encoding='utf-8').read()
    open(f'{D}/_ex.html', 'w', encoding='utf-8').write(html.replace('</body>', JS))
    r = subprocess.run([CHROME, '--headless=new', '--virtual-time-budget=12000', '--window-size=1920,1080',
                        '--dump-dom', f'file://{D}/_ex.html'], capture_output=True, text=True)
    m = re.search(r'<pre id="res">(.*?)</pre>', r.stdout, re.S)
    if not m:
        sys.exit('추출 실패')
    import html as H
    os.remove(f'{D}/_ex.html')
    return json.loads(H.unescape(m.group(1)))


def qr_png(svg):
    # SVG → PNG (Chrome 스크린샷)
    p = f'{D}/_qr.html'
    open(p, 'w').write(f'<body style="margin:0;background:#fff"><div style="width:600px;height:600px">{svg.replace("<svg", "<svg width=600 height=600", 1)}</div></body>')
    out = f'{D}/img/qr.png'
    subprocess.run([CHROME, '--headless=new', '--window-size=600,600', f'--screenshot={out}', f'file://{p}'], capture_output=True)
    os.remove(p)
    return out


def col(c, blend=True):
    a = c.get('a', 1)
    f = lambda v: int(round(v * a + 255 * (1 - a)))
    return RGBColor(f(c['r']), f(c['g']), f(c['b']))


def main():
    data = extract()
    qr = qr_png(data['qr']) if data['qr'] else None
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(1920 * PX), Emu(1080 * PX)
    blank = prs.slide_layouts[6]
    for items in data['slides']:
        sl = prs.slides.add_slide(blank)
        for it in items:
            t = it['t']
            if t == 'rect':
                w, h = it['w'], it['h']
                if w <= 0 or h <= 0:
                    continue
                rad = it.get('rad') or 0
                kind = MSO_SHAPE.ROUNDED_RECTANGLE if rad > 0.5 else MSO_SHAPE.RECTANGLE
                s = sl.shapes.add_shape(kind, Emu(int(it['x'] * PX)), Emu(int(it['y'] * PX)), Emu(int(w * PX)), Emu(int(h * PX)))
                if rad > 0.5:
                    s.adjustments[0] = min(0.5, rad / min(w, h))
                s.shadow.inherit = False
                if it.get('fill'):
                    s.fill.solid(); s.fill.fore_color.rgb = col(it['fill'])
                else:
                    s.fill.background()
                if it.get('line') and it.get('lw', 0) > 0:
                    s.line.color.rgb = col(it['line']); s.line.width = Emu(int(it['lw'] * PX))
                else:
                    s.line.fill.background()
            elif t == 'img':
                if it['w'] <= 0 or it['h'] <= 0:
                    continue
                path = urllib.parse.unquote(it['src'].replace('file://', ''))
                pic = sl.shapes.add_picture(path, Emu(int(it['x'] * PX)), Emu(int(it['y'] * PX)), Emu(int(it['w'] * PX)), Emu(int(it['h'] * PX)))
                pic.crop_left, pic.crop_top, pic.crop_right, pic.crop_bottom = max(0, it['cl']), max(0, it['ct']), max(0, it['cr']), max(0, it['cb'])
                tl, tr, br, bl = it['rad']
                if max(it['rad']) > 0.5:
                    top_only = tl > 0.5 and bl < 0.5
                    pic.auto_shape_type = MSO_SHAPE.ROUND_2_SAME_RECTANGLE if top_only else MSO_SHAPE.ROUNDED_RECTANGLE
                    av = pic._element.spPr.find(qn('a:prstGeom')).find(qn('a:avLst'))
                    if av is None:
                        av = etree.SubElement(pic._element.spPr.find(qn('a:prstGeom')), qn('a:avLst'))
                    v = int(min(50000, tl / min(it['w'], it['h']) * 100000))
                    gd = etree.SubElement(av, qn('a:gd')); gd.set('name', 'adj1' if top_only else 'adj'); gd.set('fmla', f'val {v}')
                    if top_only:
                        gd2 = etree.SubElement(av, qn('a:gd')); gd2.set('name', 'adj2'); gd2.set('fmla', 'val 0')
            elif t == 'qr' and qr:
                sl.shapes.add_picture(qr, Emu(int(it['x'] * PX)), Emu(int(it['y'] * PX)), Emu(int(it['w'] * PX)), Emu(int(it['h'] * PX)))
            elif t == 'text':
                tb = sl.shapes.add_textbox(Emu(int(it['x'] * PX)), Emu(int(it['y'] * PX)), Emu(int((it['w'] + 6) * PX)), Emu(int(it['h'] * PX)))
                tf = tb.text_frame
                tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.word_wrap = False; tf.auto_size = MSO_AUTO_SIZE.NONE; tf.vertical_anchor = MSO_ANCHOR.TOP
                p = tf.paragraphs[0]
                p.line_spacing = Pt(it['lh'] * 0.5)
                if it['href']:
                    tb.click_action.hyperlink.address = it['href']
                if it['align'] == 'c':
                    p.alignment = PP_ALIGN.CENTER
                for li, line in enumerate(it['lines']):
                    if li:
                        p.add_line_break()
                    for r in line:
                        run = p.add_run(); run.text = r['text']
                        f = run.font; f.size = Pt(r['size'] * 0.5); f.bold = r['bold']; f.name = FONT
                        f.color.rgb = col(r['color'])
                        rPr = run._r.get_or_add_rPr()
                        ea = etree.SubElement(rPr, qn('a:ea')); ea.set('typeface', FONT)
    prs.save(OUT)
    print('saved', OUT)


if __name__ == '__main__':
    main()
