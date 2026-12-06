# MOHOM UX/UI 최종 발표 자료 V8 — 8쪽 HTML 생성
# 실행: python3 gen5.py  →  v8.html   (PDF: render.sh)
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

# 01 COVER
S.append('''<section class="slide" style="padding:0">
<div class="abs" style="left:112px;top:0;bottom:0;width:980px;display:flex;flex-direction:column;justify-content:center">
<div class="k" style="font-size:20px;line-height:26px">PERSONAL UX/UI REDESIGN PROJECT</div>
<h1 style="font-size:76px;line-height:96px;letter-spacing:-2px;margin-top:40px">보험설계사의 업무에<br><span style="color:#2535C5">더 가까워지는 모홈</span></h1>
<p style="margin-top:48px;font-size:28px;line-height:42px;color:#475467">업무 경험과 비즈니스 가치의 균형을 고려한<br>모홈 UX/UI 개선 제안</p>
<div style="margin-top:96px;font-size:20px;line-height:30px;color:#667085">Product Designer 지원 · 공개 정보 기반 개인 개선 제안</div></div>
<div class="abs" style="left:1248px;top:130px"><div class="scr" style="width:372px;height:820px"><img src="img/w_home.png"></div></div></section>''')

# 02 PROBLEM
def task(n,t,d,ev,cls):
    return (f'<div style="border-top:2px solid #111827;padding-top:28px"><div style="font-size:28px;line-height:36px;font-weight:600;color:#2535C5">{n}</div>'
            f'<div style="margin-top:16px;font-size:38px;line-height:50px;font-weight:700">{t}</div>'
            f'<div style="margin-top:14px;font-size:24px;line-height:36px;color:#475467">{d}</div>'
            f'<div style="margin-top:20px;font-size:18px;line-height:27px;color:#667085"><span class="tag {cls}" style="margin-right:8px">근거</span>{ev}</div></div>')
S.append(f'''<section class="slide"><div class="k">PROBLEM &amp; EVIDENCE</div><h1>다양한 기능을 제공하는 모홈,<br>업무 목적에 따라 경험을 재정리했습니다.</h1>
<div class="abs" style="left:112px;top:316px;width:1696px;background:#F4F5F9;border-radius:20px;padding:36px 48px 40px">
<div style="font-size:20px;line-height:28px;font-weight:600;color:#667085;margin-bottom:22px">공개 후기와 화면 분석에서 확인한 활용 맥락</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:40px;font-size:26px;line-height:38px;font-weight:500">
<div>고객 상담 중<br>보험 조회·보장 확인</div><div>보험금 청구 등<br>반복 업무 지원</div><div>상담 이후<br>고객과의 관계 유지</div><div>초기 기능 탐색과<br>사용 방법 학습</div></div></div>
<div class="abs" style="left:112px;top:604px;width:1696px;display:grid;grid-template-columns:repeat(3,1fr);gap:64px">
{task('01','업무 접근 및 연결','필요한 업무를 쉽게 찾고,<br>고객을 중심으로 업무를 이어가도록','공개 후기 및 화면 분석 기반 설계 가설','g')}
{task('02','개인 브랜딩 및 구독 가치','모바일 명함과 영업 홈페이지의<br>실질적인 활용 가치를 이해하도록','공개 후기 및 화면 분석 기반 설계 가설','g')}
{task('03','AI 사용 맥락','질문을 시작하는 단계와 대화하는<br>단계에 맞는 경험을 제공하도록','기존 AI 화면 분석 및 설계 가설','b')}</div>
<div class="note abs" style="left:112px;top:946px;width:1696px">공개 사용자 후기와 기존 서비스 화면 분석을 기반으로 한 개선 제안입니다. 내부 이용 데이터와 직접 사용자 인터뷰는 확보하지 않았습니다.</div>
{foot('02')}</section>''')

# 03 HOME
S.append(f'''<section class="slide"><div class="k">01 · HOME</div><h1>핵심 업무는 먼저,<br>기존 콘텐츠는 목적에 맞게.</h1>
<div class="abs" style="left:112px;top:292px"><div class="lb" style="margin-bottom:14px">AS-IS</div><div class="scr" style="width:316px;height:684px"><img src="img/m_asis_home.png"></div></div>
<div class="abs" style="left:484px;top:292px"><div class="lb to" style="margin-bottom:14px">TO-BE</div><div class="scr" style="width:316px;height:684px"><div class="abs" style="left:4%;right:4%;top:37.5%;height:27.5%;border:3px solid #2535C5;border-radius:14px;z-index:2"></div><img src="img/w_home.png"></div></div>
<div class="abs" style="left:912px;top:336px;width:896px"><div class="lb" style="margin-bottom:32px">DESIGN DECISIONS</div>
{dc('01','핵심 업무 우선 배치','대표 업무 6개를 홈 상단에 배치해 필요한 업무에 바로 접근하도록 설계했습니다.')}
{dc('02','업무 진입 구조 개선','일관된 기능 카드와 명확한 기능명으로 업무 탐색과 선택을 지원합니다.')}
{dc('03','기존 비즈니스 콘텐츠 유지','프리미엄, 배너, 영업자료, 제휴 서비스를 목적과 우선순위에 따라 재배치했습니다.')}
<div class="hair" style="margin:44px 0 28px"></div>
<div class="lb to" style="margin-bottom:10px">EXPECTED IMPACT · 가설</div>
<div style="font-size:22px;line-height:33px;color:#475467">핵심 업무 탐색 부담을 줄이면서 기존 비즈니스 콘텐츠의 접근성을 유지합니다.</div></div>
{foot('03')}</section>''')

# 04 WORKFLOW
CW=400;CY=230;CH=1060;X=[112,672,1232]
def wstep(i,n,t,img,hl,cap):
    return (f'<div class="abs" style="left:{X[i]}px;top:336px"><div class="step"><span class="n">{n}</span><b style="font-size:26px">{t}</b></div></div>'
            + win(img,X[i],384,CW,0,0,CY,780,CH,hl)
            + f'<div class="abs note" style="left:{X[i]}px;top:{384+round(CH*CW/780)+14}px;width:{CW}px">{cap}</div>')
ar=lambda x:f'<div class="abs" style="left:{x}px;top:640px;font-size:40px;color:#B6C0F5;font-weight:300">→</div>'
S.append(f'''<section class="slide"><div class="k">02 · WORKFLOW</div><h1 class="one" style="font-size:46px;line-height:62px">업무를 찾는 것에서,<br>고객을 중심으로 업무를 이어가는 경험으로.</h1>
{impact('고객 정보의 반복 선택과 업무 간 이동 부담을 줄이는 것을 목표로 합니다.')}
<div class="abs" style="left:112px;top:276px;font-size:22px;line-height:30px;color:#475467">예정된 상담 확인부터 보장분석 준비까지 연결되는 업무 흐름</div>
{wstep(0,'01','업무 현황 파악 · 내 고객','w_cust.png',(40,864,740,1000),'예정된 상담과 관리 업무를 먼저 확인')}
{ar(X[0]+CW+40)}
{wstep(1,'02','고객 맥락 확인 · 고객 상세','w_det.png',(40,1052,740,1164),'선택한 고객의 상담 목적과 업무 확인')}
{ar(X[1]+CW+40)}
{wstep(2,'03','업무 실행 · 보험조회·분석','w_ana.png',(40,538,740,636),'선택한 고객 정보를 유지하며 분석 업무 진입')}
<div class="note abs" style="left:112px;top:990px">신규 업무 흐름 제안 · 고객 정보와 일정은 시연용 가상 데이터입니다.</div>
{foot('04')}</section>''')

# 05 PREMIUM
def cap(x,y,t,c=''):return f'<div class="lb {c} abs" style="left:{x}px;top:{y}px">{t}</div>'
HW=490;HCY=332;HCH=970;CMW=440;CCY=330;CCH=966
S.append(f'''<section class="slide"><div class="k">03 · PREMIUM</div><h1>개인 브랜딩의 가치를,<br>구독의 이유로.</h1>
{cap(112,284,'AS-IS · 구독 신청 유도')}
<img class="abs" src="img/asis_bar_clean.png" style="left:112px;top:322px;width:480px;border-radius:12px"><img class="abs" src="img/asis_cta_clean.png" style="left:112px;top:409px;width:480px;border-radius:12px">
<div class="note abs" style="left:112px;top:493px;width:480px">기존 구독 유도 목적은 유지했습니다.</div>
{cap(112,540,'TO-BE · 혜택 인지','to')}
{win('home_prem.png',112,574,480,0,30,250,720,470)}
<div class="note abs" style="left:112px;top:970px;width:540px;display:none"></div>
{cap(650,284,'TO-BE · 가치 이해','to')}
{win('sub_intro.png',650,322,HW,0,0,HCY,780,HCH)}
{cap(1200,284,'TO-BE · 요금제 선택','to')}
{win('sub_cmp.png',1200,322,CMW,0,0,CCY,780,CCH)}
<div class="note abs" style="left:650px;top:{322+round(HCH*HW/780)+10}px">핵심 혜택을 가장 크게 표현</div>
<div class="note abs" style="left:1200px;top:{322+round(CCH*CMW/780)+10}px">혜택을 이해한 후 비교 및 선택</div>
<div class="abs" style="left:112px;top:972px;width:1696px;display:flex;gap:28px;align-items:baseline"><span class="lb to">EXPECTED IMPACT · 가설</span><span style="font-size:22px;color:#475467">개인 브랜딩과 고객 관리의 가치를 이해한 후 구독을 검토하도록 설계했습니다.</span></div>
{foot('05')}</section>''')

# 06 AI
ASIS_W=287;ASIS_H=round(ASIS_W*2182/1170)
S.append(f'''<section class="slide"><div class="k">04 · AI</div><h1>질문 전에는 탐색을,<br>질문 후에는 대화에 집중하도록.</h1>
<div class="abs" style="left:112px;top:296px"><div class="lb" style="margin-bottom:14px">AS-IS</div><div class="scr" style="width:{ASIS_W}px;height:{ASIS_H}px;border-radius:28px 28px 0 0;border-bottom:0"><img src="img/m_asis_ai.png" style="height:auto;object-fit:initial"></div></div>
<div class="abs" style="left:448px;top:338px;width:1px;height:620px;background:#DFE3EC"></div>
<div class="abs" style="left:488px;top:296px"><div class="lb to" style="margin-bottom:14px">TO-BE 01 · 최초 진입</div><div class="scr" style="width:287px;height:621px"><img src="img/ai_intro.png"></div></div>
<div class="abs" style="left:808px;top:296px"><div class="lb to" style="margin-bottom:14px">TO-BE 02 · 근거 기반 추천</div><div class="scr" style="width:287px;height:621px"><img src="img/ai_chat.png"></div></div>
<div class="abs" style="left:1232px;top:296px;width:576px"><div class="lb" style="margin-bottom:28px">DESIGN DECISIONS</div>
{dc('01','조건 확인과 비교','반영한 조건을 보여주고, 희망 보험료를 바꾸면 추천이 달라집니다.')}
{dc('02','근거 확인','추천 이유와 근거, 추가 확인 조건을 구분해 직접 판단하도록 돕습니다.')}
{dc('03','업무 연결','보험료 비교와 고객 안내문 작성으로 이어집니다.')}
<div class="hair" style="margin:36px 0 24px"></div><div class="lb to" style="margin-bottom:10px">EXPECTED IMPACT · 가설</div><div style="font-size:22px;line-height:33px;color:#475467">첫 질문을 시작하는 부담을 줄이고, 대화 중 필요한 정보에 집중하도록 지원합니다.</div></div>
<div class="note abs" style="left:112px;top:966px">AI 답변은 실제 응답이 아닌 시연용 샘플입니다.</div>
{foot('06')}</section>''')

# 07 PROTOTYPE
def sc(n,t,d):
    return (f'<div style="display:flex;gap:20px;padding:16px 0;border-top:1px solid #DFE3EC"><span style="width:44px;font-size:26px;line-height:36px;font-weight:600;color:#2535C5">{n}</span>'
            f'<span><span style="font-size:26px;line-height:36px;font-weight:600">{t}</span><br><span style="font-size:19px;line-height:28px;color:#667085">{d}</span></span></div>')
S.append(f'''<section class="slide"><div class="k">05 · PROTOTYPE</div><h1>화면을 넘어,<br>실제 사용 흐름으로 구현했습니다.</h1>
<a href="{URL}" class="abs" style="left:112px;top:296px;width:600px;height:640px;background:#F4F5F9;border-radius:24px;display:flex;align-items:center;justify-content:center;text-decoration:none"><div class="scr" style="width:276px;height:598px;border-radius:30px"><img src="img/w_home.png"></div></a>
<div class="note abs" style="left:112px;top:952px">대표 화면 · 링크를 누르거나 QR을 스캔하면 프로토타입이 열립니다.</div>
<div class="abs" style="left:800px;top:296px;width:1008px">
<div class="lb" style="margin-bottom:6px">시연 시나리오 · 고객 상담을 준비하는 보험설계사</div>
{sc('A','개인 브랜딩과 프리미엄 · 15~20초','홈 → 프리미엄 혜택 → 명함·홈페이지 미리보기 → 요금제 비교')}{sc('B','근거 기반 AI 추천 · 30~40초','간병인 보험 비교 질문 → 조건·추천 이유·비교표 → 추천 근거 → 희망 보험료 변경')}{sc('C','실제 업무 연결 · 15~20초','고객 안내문 만들기 → 편집 → 필수 문구 확인 → 검토 → 복사')}
<div style="border-top:1px solid #DFE3EC;padding-top:16px;font-size:18px;line-height:27px;color:#667085">AI 응답·결제·고객 데이터는 시연용 샘플이며, 실제 모홈 서비스와 연동되지 않습니다.</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:20px"><a href="{URL}" style="display:block;text-decoration:none"><div style="font-size:32px;line-height:42px;font-weight:600;color:#2535C5">프로토타입 직접 열어보기 ↗</div><div style="margin-top:6px;font-size:22px;line-height:30px;color:#667085">mohom.vercel.app</div></a><div id="qr" style="width:120px;height:120px"></div></div></div>
{foot('07')}</section>''')

# 08 CLOSING
S.append('''<section class="slide" style="padding:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<div style="font-size:72px;line-height:112px;font-weight:700;letter-spacing:-1px;color:#111827">보험설계사에게는 더 편리한 업무를,<br><span style="color:#2535C5">모홈에는 더 많은 성장의 기회를.</span></div>
<div style="margin-top:72px;font-size:36px;line-height:48px;color:#475467">감사합니다.</div></section>''')

HEAD=('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>MOHOM UX/UI 개선 제안 V8</title>'
 '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">'
 f'<style>{CSS}</style></head><body>')
TAIL=('<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>'
 f'<script>var q=qrcode(0,"M");q.addData("{URL}");q.make();document.getElementById("qr").innerHTML=q.createSvgTag({{cellSize:4,margin:0,scalable:true}});</script></body></html>')
open(f'{D}/v8.html','w',encoding='utf-8').write(HEAD+'\n'.join(S)+TAIL)
print(len(S),'slides')
