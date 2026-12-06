# 프로토타입(to-be/mohom-tobe.html)에서 슬라이드용 화면 캡처. 사용: python3 capture.py 이름 "JS" 
import sys,subprocess,os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))
name,script=sys.argv[1],sys.argv[2]
s=open(f'{D}/../../to-be/mohom-tobe.html',encoding='utf-8').read()
s=s.replace('</body>','<script>setTimeout(()=>{try{'+script+'}catch(e){document.title="E"+e.message}},400)</script></body>')
os.makedirs('/private/tmp/claude-501/s/966638294886/scratchpad/_cap',exist_ok=True)
open(f'/private/tmp/claude-501/s/966638294886/scratchpad/_cap/{name}.html','w',encoding='utf-8').write(s)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--force-device-scale-factor=2','--virtual-time-budget=9000',f'--screenshot=/private/tmp/claude-501/s/966638294886/scratchpad/_cap/{name}_raw.png','--window-size=520,980',f'file:///private/tmp/claude-501/s/966638294886/scratchpad/_cap/{name}.html'],capture_output=True)
im=Image.open(f'/private/tmp/claude-501/s/966638294886/scratchpad/_cap/{name}_raw.png'); print(im.size)
im.crop((130,48,910,1736)).save(f'{D}/img/{name}.png')
