# MOHOM UX/UI 최종 발표 자료 V5 — 8쪽(부록 삭제) HTML 생성
# 실행: python3 gen5.py  →  v5.html   (PDF: render.sh)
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
.abs{position:absolute}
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

S = []

# ── 01 표지 ────────────────────────────────────────────────
S.append('''<section class="slide" style="padding:0">
<div class="abs" style="left:112px;top:0;bottom:0;width:980px;display:flex;flex-direction:column;justify-content:center">
<div class="k" style="font-size:20px;line-height:26px">PERSONAL UX/UI REDESIGN PROJECT</div>
<h1 style="font-size:76px;line-height:96px;letter-spacing:-2px;margin-top:40px">보험설계사의 업무에<br><span style="color:#2535C5">더 가까워지는 모홈</span></h1>
<p style="margin-top:48px;font-size:28px;line-height:42px;color:#475467">업무 경험과 비즈니스 가치의 균형을 고려한<br>모홈 UX/UI 개선 제안</p>
<div style="margin-top:96px;font-size:20px;line-height:30px;color:#667085">Product Designer 지원 · 공개 정보 기반 개인 개선 제안</div></div>
<div class="abs" style="left:1248px;top:130px"><div class="scr" style="width:372px;height:820px"><img src="img/home.png"></div></div></section>''')

# ── 02 문제 정의 및 개선 근거 ────────────────────────────
def task(n, t, d, tag, cls):
    return (f'<div style="border-top:2px solid #111827;padding-top:28px"><div style="font-size:28px;line-height:36px;font-weight:600;color:#2535C5">{n}</div>'
            f'<div style="margin-top:16px;font-size:38px;line-height:50px;font-weight:700">{t}</div>'
            f'<div style="margin-top:14px;font-size:24px;line-height:36px;color:#475467">{d}</div>'
            f'<div style="margin-top:20px"><span class="tag {cls}">{tag}</span></div></div>')
S.append(f'''<section class="slide"><div class="k">PROBLEM &amp; EVIDENCE</div><h1>다양한 기능을 제공하는 모홈,<br>업무 목적에 따라 경험을 재정리했습니다.</h1>
<div class="abs" style="left:112px;top:316px;width:1696px;background:#F4F5F9;border-radius:20px;padding:36px 48px 40px">
<div style="font-size:20px;line-height:28px;font-weight:600;color:#667085;margin-bottom:22px">공개 후기와 화면 분석에서 확인한 활용 맥락</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:40px;font-size:26px;line-height:38px;font-weight:500">
<div>고객 상담 중<br>보험 조회·보장 확인</div><div>보험금 청구 등<br>반복 업무 지원</div><div>상담 이후<br>고객과의 관계 유지</div><div>초기 기능 탐색과<br>사용 방법 학습</div></div></div>
<div class="abs" style="left:112px;top:604px;width:1696px;display:grid;grid-template-columns:repeat(3,1fr);gap:64px">
{task('01','업무 접근성','핵심 업무를 더 쉽게 발견하고<br>시작하도록 개선','근거 · 공개 후기 및 화면 분석','g')}
{task('02','구독 가치 전달','구독 신청에 앞서 실제 업무<br>혜택을 이해하도록 개선','근거 · 공개 후기 및 화면 분석을 바탕으로 한 설계 가설','g')}
{task('03','AI 사용 맥락','질문을 시작하는 단계와 대화하는<br>단계에 맞는 UI 제공','근거 · 화면 분석 및 설계 가설','b')}</div>
<div class="note abs" style="left:112px;top:946px;width:1696px">공개 사용자 후기와 기존 서비스 화면 분석을 기반으로 한 개선 제안입니다. 내부 이용 데이터와 직접 사용자 인터뷰는 확보하지 않았습니다.</div>
{foot('02')}</section>''')

# ── 03 홈 ─────────────────────────────────────────────────
S.append(f'''<section class="slide"><div class="k">01 · HOME</div><h1>핵심 업무는 먼저,<br>기존 콘텐츠는 목적에 맞게.</h1>
<div class="abs" style="left:112px;top:292px"><div class="lb" style="margin-bottom:14px">AS-IS</div><div class="scr" style="width:316px;height:684px"><img src="img/m_asis_home.png"></div></div>
<div class="abs" style="left:484px;top:292px"><div class="lb to" style="margin-bottom:14px">TO-BE</div><div class="scr" style="width:316px;height:684px"><div class="abs" style="left:2%;right:2%;top:31%;height:33.6%;border:3px solid #2535C5;border-radius:14px;z-index:2"></div><img src="img/home.png"></div></div>
<div class="abs" style="left:912px;top:336px;width:896px"><div class="lb" style="margin-bottom:32px">DESIGN DECISIONS</div>
{dc('01','핵심 업무 우선 배치','대표 업무 6개를 홈 상단에 배치해 필요한 업무에 바로 접근하도록 설계했습니다.')}
{dc('02','초기 사용 지원','처음 사용하는 설계사를 위한 가이드는 필요할 때 펼쳐 볼 수 있도록 구성했습니다.')}
{dc('03','기존 비즈니스 콘텐츠 유지','프리미엄, 배너, 영업자료, 제휴 서비스를 목적에 따라 재배치했습니다.')}
<div class="hair" style="margin:44px 0 28px"></div>
<div class="lb to" style="margin-bottom:10px">EXPECTED IMPACT · 가설</div>
<div style="font-size:22px;line-height:33px;color:#475467">핵심 업무 탐색 부담을 줄이면서 기존 비즈니스 콘텐츠의 접근성을 유지하는 것을 목표로 합니다.</div></div>
{foot('03')}</section>''')

# ── 04 프리미엄 ──────────────────────────────────────────
def pstep(x, n, t, cap, img):
    return (f'<div class="abs" style="left:{x}px;top:340px;width:380px"><div class="step" style="margin-bottom:14px"><span class="n">{n}</span><b>{t}</b><span>{cap}</span></div>'
            f'<div class="scr" style="width:280px;height:606px"><img src="img/{img}"></div></div>')
arrow = lambda x: f'<div class="abs" style="left:{x}px;top:640px;font-size:44px;color:#B6C0F5;font-weight:300">→</div>'
S.append(f'''<section class="slide"><div class="k">02 · PREMIUM</div><h1>혜택을 이해하고,<br>내 업무에 맞는 요금제를 선택하도록.</h1>
{impact('혜택에 대한 이해와 요금제 선택의 명확성을 높이고, 실제 구독 전환에 미치는 영향은 추후 검증합니다.','가격·체험 조건은 프로토타입 시뮬레이션 값이며 확정 정책이 아닙니다.')}
<div class="lb abs" style="left:112px;top:296px">AS-IS</div>
<div class="abs" style="left:112px;top:340px;width:440px"><div style="font-size:22px;line-height:33px;color:#475467">홈과 상세 화면 하단에 고정된 구독 배너로 신청을 안내합니다. 구독 유도 목적은 그대로 유지했습니다.</div>
<div style="font-size:18px;line-height:26px;font-weight:600;color:#667085;margin:40px 0 12px">홈 · 구독 안내</div><img src="img/asis_bar_clean.png" style="display:block;width:440px">
<div style="font-size:18px;line-height:26px;font-weight:600;color:#667085;margin:32px 0 12px">혜택 소개 · 신청</div><img src="img/asis_cta_clean.png" style="display:block;width:440px"></div>
<div class="abs" style="left:608px;top:296px;width:1px;height:704px;background:#DFE3EC"></div>
<div class="lb to abs" style="left:656px;top:296px">TO-BE</div>
{pstep(656,'01','혜택 인지','홈 프리미엄 카드','home_prem.png')}{arrow(950)}
{pstep(1048,'02','가치 이해','혜택 소개 화면','sub_intro.png')}{arrow(1342)}
{pstep(1440,'03','요금제 선택','요금제 비교 화면','sub_cmp.png')}
{foot('04')}</section>''')

# ── 05 AI ────────────────────────────────────────────────
# AS-IS 캡처는 '알아두면 좋아요' 카드가 잘려 있어 그 위(2182px)에서 정리해 보여 준다.
ASIS_W = 287; ASIS_H = round(ASIS_W * 2182 / 1170)
S.append(f'''<section class="slide"><div class="k">03 · AI</div><h1>질문 전에는 탐색을,<br>질문 후에는 대화에 집중하도록.</h1>
{impact('첫 질문을 시작하는 부담을 줄이고, 대화 중에는 필요한 정보에 집중하도록 지원하는 것을 목표로 합니다.')}
<div class="abs" style="left:112px;top:296px"><div class="lb" style="margin-bottom:14px">AS-IS</div><div class="scr" style="width:{ASIS_W}px;height:{ASIS_H}px;border-radius:28px 28px 0 0;border-bottom:0"><img src="img/m_asis_ai.png" style="height:auto;object-fit:initial"></div></div>
<div class="abs" style="left:448px;top:338px;width:1px;height:620px;background:#DFE3EC"></div>
<div class="abs" style="left:488px;top:296px"><div class="lb to" style="margin-bottom:14px">TO-BE 01 · 최초 진입</div><div class="scr" style="width:287px;height:621px"><img src="img/ai_intro.png"></div></div>
<div class="abs" style="left:808px;top:296px"><div class="lb to" style="margin-bottom:14px">TO-BE 02 · 대화 진행</div><div class="scr" style="width:287px;height:621px"><img src="img/ai_chat.png"></div></div>
<div class="abs" style="left:1232px;top:354px;width:576px"><div class="lb" style="margin-bottom:32px">DESIGN DECISIONS</div>
{dc('01','질문 탐색 지원','보험 업무 맥락에 맞는 추천 질문을 제공했습니다.')}
{dc('02','사용자 제어','추천 질문은 입력창에 채워지고, 확인·수정 후 직접 전송합니다.')}
{dc('03','상태별 UI 분리','대화가 시작되면 초기 안내를 줄이고 질문과 답변에 집중하도록 구성했습니다.')}</div>
<div class="note abs" style="left:112px;top:966px">AI 답변은 실제 응답이 아닌 샘플입니다.</div>
{foot('05')}</section>''')

# ── 06 프로토타입 ────────────────────────────────────────
URL = 'https://mohom.vercel.app/'
def sc(n, t):
    return (f'<div style="display:flex;gap:20px;padding:22px 0;border-top:1px solid #DFE3EC"><span style="width:44px;font-size:28px;line-height:38px;font-weight:600;color:#2535C5">{n}</span>'
            f'<span style="font-size:28px;line-height:38px;font-weight:500">{t}</span></div>')
S.append(f'''<section class="slide"><div class="k">04 · PROTOTYPE</div><h1>화면을 넘어,<br>실제 사용 흐름으로 구현했습니다.</h1>
<a href="{URL}" class="abs" style="left:112px;top:312px;width:640px;height:640px;background:#F4F5F9;border-radius:24px;display:flex;align-items:center;justify-content:center;text-decoration:none"><div class="scr" style="width:286px;height:620px;border-radius:30px"><img src="img/home.png"></div></a>
<div class="note abs" style="left:112px;top:972px">대표 화면 · 링크를 누르거나 QR을 스캔하면 인터랙티브 프로토타입이 열립니다.</div>
<div class="abs" style="left:880px;top:312px;width:928px">
<div class="lb" style="margin-bottom:12px">시연 시나리오</div>
<div style="font-size:22px;line-height:33px;color:#475467;margin-bottom:28px">고객 상담을 준비하는 보험설계사</div>
{sc('01','홈에서 핵심 업무 확인')}{sc('02','모홈 AI에서 질문 선택 및 입력')}{sc('03','프리미엄 혜택 확인')}{sc('04','요금제 비교 및 선택')}
<div style="border-top:1px solid #DFE3EC;padding-top:22px;font-size:18px;line-height:27px;color:#667085">AI 응답·결제·고객 데이터는 샘플이며 실제 모홈 서비스와 연동되지 않습니다.</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:36px"><a href="{URL}" style="display:block;text-decoration:none"><div style="font-size:32px;line-height:42px;font-weight:600;color:#2535C5">프로토타입 직접 열어보기 ↗</div><div style="margin-top:8px;font-size:22px;line-height:30px;color:#667085">mohom.vercel.app</div></a><div id="qr" style="width:144px;height:144px"></div></div></div>
{foot('06')}</section>''')

# ── 07 핵심 메시지 ─────────────────────────────────────
S.append('''<section class="slide" style="padding:0;display:flex;align-items:center;justify-content:center;text-align:center">
<div style="font-size:72px;line-height:112px;font-weight:700;letter-spacing:-1px;color:#111827">보험설계사에게는 더 편리한 업무를,<br><span style="color:#2535C5">모홈에는 더 많은 성장의 기회를.</span></div></section>''')

# ── 08 감사 인사 ───────────────────────────────────────
S.append('''<section class="slide" style="padding:0;display:flex;align-items:center;justify-content:center;text-align:center">
<div style="font-size:96px;line-height:128px;font-weight:700;letter-spacing:-1px;color:#111827">감사합니다.</div></section>''')

HEAD = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>MOHOM UX/UI 개선 제안 V7</title>'
        '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css">'
        f'<style>{CSS}</style></head><body>')
TAIL = ('<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>'
        f'<script>var q=qrcode(0,"M");q.addData("{URL}");q.make();document.getElementById("qr").innerHTML=q.createSvgTag({{cellSize:4,margin:0,scalable:true}});</script></body></html>')
open(f'{D}/v5.html', 'w', encoding='utf-8').write(HEAD + '\n'.join(S) + TAIL)
print(len(S), 'slides')
