# MOHOM UX/UI 최종 발표 자료 V9 — 8쪽 HTML 생성
# 실행: python3 gen9.py  →  v9.html   (PDF: render.sh)
import os
D = os.path.dirname(os.path.abspath(__file__))

CSS = """
@page{size:1920px 1080px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff}
body{font-family:"Pretendard","Apple SD Gothic Neo","Noto Sans KR",sans-serif;color:#111827;-webkit-font-smoothing:antialiased;word-break:keep-all}
.slide{width:1920px;height:1080px;position:relative;overflow:hidden;page-break-after:always;break-after:page;background:#fff;padding:80px 112px}
.k{font-size:18px;line-height:23px;font-weight:700;letter-spacing:.06em;color:#2535C5}
h1{font-size:52px;line-height:68px;font-weight:700;letter-spacing:-1px;margin-top:18px;color:#111827}
h1.one{font-size:48px;line-height:62px}
.foot{position:absolute;left:112px;right:112px;bottom:32px;display:flex;justify-content:space-between;font-size:16px;color:#667085}
.lb{font-size:20px;line-height:26px;font-weight:600;letter-spacing:.04em;color:#667085}
.lb.to{color:#2535C5}
.abs,.win.abs{position:absolute}
.note{font-size:18px;line-height:27px;color:#667085}
.scr{position:relative;overflow:hidden;border:1px solid #DFE3EC;border-radius:28px;background:#fff}
.scr img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.win{position:relative;overflow:hidden;border:1px solid #DFE3EC;border-radius:20px;background:#fff}
.win img{position:absolute;left:0;display:block}
.imp{position:absolute;left:1232px;top:80px;width:576px}
.imp .lb{margin-bottom:12px}
.imp p{font-size:22px;line-height:33px;color:#475467}
.imp p.sm{font-size:18px;line-height:27px;color:#667085;margin-top:10px}
.dc{display:flex;gap:20px;margin-bottom:40px}
.dc:last-child{margin-bottom:0}
.dc .n{flex:none;width:44px;font-size:28px;line-height:38px;font-weight:600;color:#2535C5}
.dc h2{font-size:30px;line-height:40px;font-weight:600;color:#111827}
.dc p{font-size:22px;line-height:33px;color:#475467;margin-top:12px}
.hair{height:1px;background:#DFE3EC}
.step{display:flex;align-items:baseline;gap:14px}
.step .n{font-size:24px;line-height:32px;font-weight:600;color:#2535C5}
.step b{font-size:28px;line-height:38px;font-weight:600}
.step span{font-size:20px;line-height:30px;color:#667085}
.q{position:absolute;right:112px;top:78px;display:flex;gap:14px;align-items:center;font-size:20px;line-height:30px;color:#475467}
.q i{font-style:normal;font-size:16px;font-weight:700;letter-spacing:.08em;color:#2535C5;background:#EBEFFE;border-radius:8px;padding:2px 12px}
.tag{display:inline-block;font-size:16px;line-height:24px;font-weight:700;border-radius:8px;padding:2px 12px}
.tag.g{background:#EEF0F4;color:#475467}.tag.b{background:#EBEFFE;color:#2535C5}
table{border-collapse:collapse;width:100%}
th{font-size:20px;line-height:28px;text-align:left;color:#667085;font-weight:600;padding:14px 20px;border-bottom:2px solid #111827}
td{font-size:26px;line-height:38px;padding:38px 20px;border-bottom:1px solid #DFE3EC;vertical-align:middle;color:#111827}
td.m{color:#475467}
"""

def foot(n):
    return f'<div class="foot"><span>MOHOM UX/UI REDESIGN · 개인 개선 제안</span><span>{n}</span></div>'

def impact(text, sm=None):
    s = f'<p class="sm">{sm}</p>' if sm else ''
    return f'<div class="imp"><div class="lb to">EXPECTED IMPACT · 가설</div><p>{text}</p>{s}</div>'

def dc(n, h, p):
    return f'<div class="dc"><div class="n">{n}</div><div><h2>{h}</h2><p>{p}</p></div></div>'


def win(img,x,y,w,h,cx,cy,cw,ch,hl=None):
    s=w/cw; hh=round(ch*s)
    box=''
    if hl: box=f'<div class="abs" style="left:{round((hl[0]-cx)*s)}px;top:{round((hl[1]-cy)*s)}px;width:{round((hl[2]-hl[0])*s)}px;height:{round((hl[3]-hl[1])*s)}px;border:3px solid #2535C5;border-radius:12px;z-index:2"></div>'
    return f'<div class="win abs" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px">{box}<img src="img/{img}" style="top:{-round(cy*s)}px;width:{round(780*s)}px;left:{-round(cx*s)}px"></div>'


S=[]
URL='https://mohom.vercel.app/'
def sec(k,h,extra=''):
    return f'<div class="k">{k}</div><h1>{h}</h1>'
def cap(x,y,t,c=''):return f'<div class="lb {c} abs" style="left:{x}px;top:{y}px">{t}</div>'
def pt(n,t,d):
    return (f'<div style="display:flex;gap:24px;margin-bottom:44px"><div style="flex:none;width:48px;font-size:30px;line-height:40px;font-weight:600;color:#2535C5">{n}</div>'
            f'<div><div style="font-size:32px;line-height:44px;font-weight:600">{t}</div><div style="margin-top:12px;font-size:24px;line-height:38px;color:#475467">{d}</div></div></div>')
def badge(x,y,n):
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:36px;height:36px;border-radius:18px;background:#2535C5;color:#fff;font-size:20px;line-height:36px;text-align:center;font-weight:700;z-index:3">{n}</div>'

# 01 COVER
S.append("""<section class="slide" style="padding:0;background:#F4F5F9">
<div class="abs" style="left:160px;top:84px;font-size:32px;line-height:40px;font-weight:800;letter-spacing:.02em;color:#2535C5">MOHOM</div>
<div class="abs" style="left:160px;top:0;bottom:0;width:1500px;display:flex;flex-direction:column;justify-content:center">
<h1 style="font-size:88px;line-height:120px;letter-spacing:-2px;margin:0">서비스를 이해하고,<br><span style="color:#2535C5">스스로 판단할 수 있는 모홈</span></h1>
<p style="margin-top:56px;font-size:32px;line-height:50px;color:#475467">보험설계사의 업무 경험과 비즈니스 가치를 연결하는<br>UX/UI 개선 제안</p></div>
<div class="abs" style="left:160px;right:160px;bottom:84px;display:flex;justify-content:space-between;font-size:20px;line-height:28px;color:#667085"><span style="letter-spacing:.08em">UX/UI REDESIGN PROPOSAL</span><span>Product Designer 지원 · 공개 정보 기반 개인 개선 제안</span></div></section>""")

# 02 BACKGROUND
def col(n,k,t,q):
    return (f'<div style="border-top:2px solid #111827;padding-top:36px"><div style="font-size:22px;line-height:30px;font-weight:700;letter-spacing:.08em;color:#2535C5">{n} · {k}</div>'
            f'<div style="margin-top:28px;font-size:44px;line-height:58px;font-weight:700">{t}</div>'
            f'<div style="margin-top:28px;font-size:28px;line-height:46px;color:#475467">{q}</div></div>')
S.append(f"""<section class="slide" style="padding-top:112px"><div class="k">BACKGROUND &amp; PROBLEM</div><h1 style="margin-top:24px">다양한 기능만큼 중요한 것은<br>그 가치를 이해하는 경험입니다.</h1>
<div class="abs" style="left:112px;top:456px;width:1696px;display:grid;grid-template-columns:repeat(3,1fr);gap:80px">
{col('01','DISCOVER','서비스 이해','처음 모홈을 사용하는 설계사는<br>어떤 기능부터 활용해야 할까?')}
{col('02','DECIDE','구독 가치 판단','어떤 요금제가 나의 업무에<br>더 도움이 될까?')}
{col('03','TRUST','AI 정보 판단','AI가 제안한 정보를<br>어떤 근거로 판단할 수 있을까?')}</div>
<div class="abs" style="left:112px;top:800px;width:1696px;background:#EBEFFE;border-radius:20px;padding:36px 48px;font-size:30px;line-height:46px;font-weight:600;color:#2535C5">기존 비즈니스 목적을 유지하면서, 사용자의 이해와 판단을 돕는 방향으로 개선했습니다.</div>
<div class="note abs" style="left:112px;top:952px;width:1696px">공개 사용자 후기와 기존 화면 분석을 바탕으로 한 설계 가설입니다. 내부 이용 데이터와 직접 사용자 인터뷰는 확보하지 못했습니다.</div></section>""")

# 03 DISCOVER
S.append(f"""<section class="slide"><div class="k">DISCOVER · HOME</div><h1>처음 사용하는 설계사도<br>핵심 업무를 빠르게 파악하도록</h1>
<div class="abs" style="left:112px;top:316px">{cap(0,0,'AS-IS').replace('abs','')}<div class="scr" style="width:312px;height:675px;margin-top:14px"><img src="img/m_asis_home.png"></div></div>
<div class="abs" style="left:504px;top:316px">{cap(0,0,'TO-BE','to').replace('abs','')}<div class="scr" style="width:312px;height:675px;margin-top:14px">
<div class="abs" style="left:3.5%;right:3.5%;top:33.5%;height:32%;border:3px solid #2535C5;border-radius:14px;z-index:2"></div>
<div class="abs" style="left:3.5%;right:3.5%;top:68.2%;height:6.5%;border:3px solid #2535C5;border-radius:14px;z-index:2"></div>
<img src="img/w_home.png"></div></div>
{badge(838,404,1)}{badge(838,706,2)}
<div class="abs" style="left:976px;top:372px;width:832px">
{pt('01','핵심 업무 중심의 구성','내 고객 · 보험금 청구 · 보험조회·분석 등 대표 업무 6개를 홈 상단에 먼저 보여줍니다.')}
{pt('02','선택해서 보는 사용 가이드','‘모홈이 처음이라면?’을 펼쳐 기능의 활용 목적을 확인하고 실제 화면으로 이동합니다. 기존 사용자의 업무 진입은 방해하지 않습니다.')}
{pt('03','업무 화면으로 바로 연결','내 고객, 보험료 비교 등 핵심 업무 상세 화면으로 이어집니다.')}</div>
<div class="note abs" style="left:976px;top:952px">고객 정보·일정은 시연용 가상 데이터입니다.</div></section>""")

# 04 BUSINESS BALANCE
S.append(f"""<section class="slide"><div class="k">BUSINESS BALANCE</div><h1>비즈니스 노출은 유지하되,<br>서비스 탐색을 방해하지 않도록</h1>
{cap(112,316,'AS-IS · 지속적인 노출')}
<img class="abs" src="img/asis_bar_clean.png" style="left:112px;top:364px;width:760px;border-radius:14px">
<img class="abs" src="img/asis_cta_clean.png" style="left:112px;top:508px;width:760px;border-radius:14px">
<div class="note abs" style="left:112px;top:656px;width:760px">광고·프로모션 배너와 상시 구독 CTA를 함께 노출하는 구조</div>
{cap(1048,316,'TO-BE · 맥락에 따른 노출','to')}
<img class="abs" src="img/z_premcard.png" style="left:1048px;top:364px;width:640px;border-radius:14px;border:1px solid #DFE3EC">
<div class="note abs" style="left:1048px;top:752px;width:760px">핵심 업무 아래에서 프리미엄 가치를 소개 · 상세 화면에서는 고정 CTA 유지</div>
<div class="abs" style="left:112px;top:800px;width:1696px;height:1px;background:#DFE3EC"></div>
<div class="abs" style="left:112px;top:840px;width:1696px;display:grid;grid-template-columns:repeat(3,1fr);gap:64px">
<div><div style="font-size:30px;line-height:40px;font-weight:700;color:#2535C5">Preserve</div><div style="margin-top:10px;font-size:24px;line-height:36px;color:#475467">기존 비즈니스 목적 유지</div></div>
<div><div style="font-size:30px;line-height:40px;font-weight:700;color:#2535C5">Prioritize</div><div style="margin-top:10px;font-size:24px;line-height:36px;color:#475467">업무와 콘텐츠의 우선순위 조정</div></div>
<div><div style="font-size:30px;line-height:40px;font-weight:700;color:#2535C5">Contextualize</div><div style="margin-top:10px;font-size:24px;line-height:36px;color:#475467">사용 맥락에 따른 구독 유도</div></div></div>
<div class="note abs" style="left:112px;top:984px;width:1696px">구독 전환에 미치는 영향은 검증 전이며, 향후 핵심 업무 진입 시간과 프리미엄 상세 진입률 등으로 확인할 계획입니다.</div></section>""")

# 05 DECIDE
H5=560;CX=[112,700,1288]
S.append(f"""<section class="slide"><div class="k">DECIDE · PREMIUM</div><h1>구독을 권유하기보다,<br>나에게 필요한 혜택을 판단하도록</h1>
{cap(112,316,'AS-IS · 기존 프리미엄 화면')}
{win('m_asis_pre.png',112,364,520,0,0,80,780,round(H5*780/520))}
{cap(700,316,'TO-BE 01 · 가치 이해','to')}
{win('sub_intro.png',700,364,520,0,0,300,780,round(H5*780/520))}
{cap(1288,316,'TO-BE 02 · 요금제 비교','to')}
{win('sub_cmp.png',1288,364,520,0,0,300,780,round(H5*780/520))}
<div class="abs" style="left:112px;top:956px;width:1696px;display:flex;gap:28px;align-items:baseline;font-size:24px;line-height:36px;color:#2535C5;font-weight:600"><span>가치 이해</span><span style="color:#B6C0F5">→</span><span>서비스 경험</span><span style="color:#B6C0F5">→</span><span>요금제 비교</span><span style="color:#B6C0F5">→</span><span>구독 판단</span><span class="note" style="margin-left:40px;font-weight:400">미리보기 인터랙션은 프로토타입에서 · 가격과 체험 조건은 시뮬레이션 값</span></div></section>""")

# 06 TRUST
H6=560
S.append(f"""<section class="slide"><div class="k">TRUST · EXPLAINABLE AI</div><h1>AI의 답변을 받아들이는 것에서<br>근거를 확인하고 판단하는 경험으로</h1>
{cap(112,316,'AS-IS · 기존 AI 화면')}
{win('m_asis_ai.png',112,364,520,0,0,70,780,round(H6*780/520))}
{cap(700,316,'TO-BE 01 · 추천 결과와 근거','to')}
{win('v9_ai_rec.png',700,364,520,0,0,215,780,round(H6*780/520))}
{cap(1288,316,'TO-BE 02 · 상품 비교와 추가 확인','to')}
{win('v9_ai_tbl.png',1288,364,520,0,0,215,780,round(H6*780/520))}
<div class="abs" style="left:112px;top:956px;width:1696px;display:flex;gap:56px;align-items:baseline;font-size:24px;line-height:36px;color:#2535C5;font-weight:600"><span>추천 이유</span><span>근거 데이터</span><span>추가 확인 조건</span><span class="note" style="margin-left:24px;font-weight:400">상품명은 실제 판매 상품 예시이며 보험료·보장 수치는 시연용 가상 데이터입니다.</span></div></section>""")

# 07 PROTOTYPE
def sc(n,t,sec,d):
    return (f'<div style="display:flex;gap:24px;padding:28px 0;border-top:1px solid #DFE3EC"><span style="width:48px;font-size:28px;line-height:38px;font-weight:600;color:#2535C5">{n}</span>'
            f'<span><span style="font-size:30px;line-height:40px;font-weight:600">{t}</span><span style="margin-left:14px;font-size:20px;color:#667085">{sec}</span><br><span style="font-size:22px;line-height:34px;color:#667085">{d}</span></span></div>')
S.append(f"""<section class="slide"><div class="k">INTERACTIVE PROTOTYPE</div><h1>서비스 이해에서<br>실제 업무 활용까지</h1>
<a href="{URL}" class="abs" style="left:112px;top:316px;width:640px;height:640px;background:#F4F5F9;border-radius:24px;display:flex;align-items:center;justify-content:center;text-decoration:none"><div class="scr" style="width:276px;height:598px;border-radius:30px"><img src="img/w_home.png"></div></a>
<div class="abs" style="left:840px;top:316px;width:968px">
<div class="lb" style="margin-bottom:12px">시연 순서</div>
{sc('01','서비스 이해','15초','홈 → 사용 가이드 → 핵심 업무 → 내 고객')}
{sc('02','구독 가치 판단','20초','프리미엄 혜택 → 명함·홈페이지 미리보기 → 요금제 비교')}
{sc('03','AI 추천 근거 확인','35초','보험 비교 질문 → 추천 이유·근거 → 조건 변경 → 추천 결과 변경')}
<div style="border-top:1px solid #DFE3EC;padding-top:28px;display:flex;justify-content:space-between;align-items:center"><a href="{URL}" style="text-decoration:none"><div style="font-size:32px;line-height:42px;font-weight:600;color:#2535C5">프로토타입 직접 열어보기 ↗</div><div style="margin-top:6px;font-size:22px;line-height:30px;color:#667085">mohom.vercel.app</div></a><div id="qr" style="width:120px;height:120px"></div></div></div>
<div class="note abs" style="left:112px;top:976px">AI 응답·결제·고객 데이터는 시연용 샘플이며, 실제 모홈 서비스와 연동되지 않습니다.</div></section>""")

# 08 CLOSING
S.append("""<section class="slide" style="padding:0;background:#F4F5F9">
<div class="abs" style="left:160px;top:84px;font-size:32px;line-height:40px;font-weight:800;letter-spacing:.02em;color:#2535C5">MOHOM</div>
<div class="abs" style="left:160px;top:0;bottom:0;width:1600px;display:flex;flex-direction:column;justify-content:center">
<div style="font-size:72px;line-height:108px;font-weight:700;letter-spacing:-1.5px">서비스의 가치를 이해하고,<br>근거를 바탕으로 판단하며,<br><span style="color:#2535C5">자신 있게 업무를 시작할 수 있도록.</span></div>
<div style="margin-top:56px;font-size:28px;line-height:46px;color:#475467">보험설계사의 더 나은 업무 경험이<br>모홈의 비즈니스 가치로 이어지기를 기대합니다.</div></div>
<div class="abs" style="left:160px;bottom:84px;font-size:32px;line-height:44px;font-weight:600;color:#2535C5">감사합니다.</div></section>""")

HEAD=('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>MOHOM UX/UI 개선 제안 V9</title>'
 '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">'
 f'<style>{CSS}</style></head><body>')
TAIL=('<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>'
 f'<script>var q=qrcode(0,"M");q.addData("{URL}");q.make();document.getElementById("qr").innerHTML=q.createSvgTag({{cellSize:4,margin:0,scalable:true}});</script></body></html>')
open(f'{D}/v9.html','w',encoding='utf-8').write(HEAD+'\n'.join(S)+TAIL)
print(len(S),'slides')
