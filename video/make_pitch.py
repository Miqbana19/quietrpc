from PIL import Image, ImageDraw, ImageFont
import os, subprocess
W,H=1280,720
def font(s):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,s)
    return ImageFont.load_default()
slides=[
 ("QuietRPC","BNB Chain RPC through the Nym mixnet.","BNB Privacy Hackathon - Nym track"),
 ("The problem","Your RPC node sees your IP.","And your timing. And every address you query."),
 ("The fix","Same RPC calls. Through the mixnet.","Sphinx packets, shuffled and delayed. DNS at exit."),
 ("Evidence","Exit IP changed. RPC still answers.","Direct 87.81.244.76 -> mixnet 128.127.180.97"),
 ("BSC via mixnet","Testnet block + mainnet chain: 200.","Latency 8-16 s. That delay is the privacy."),
 ("Coverage 3/3","IP probe + 2 RPC probes routed.","Read-only. No funds. Try it live in your browser."),
]
os.makedirs("video",exist_ok=True)
for i,(t,a,b) in enumerate(slides):
    im=Image.new("RGB",(W,H),(11,18,32)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,14],fill=(45,212,191))
    d.text((80,180),t,font=font(72),fill=(45,212,191))
    d.text((80,300),a,font=font(40),fill=(230,237,243))
    d.text((80,370),b,font=font(34),fill=(148,163,184))
    d.text((80,640),f"QuietRPC  {i+1}/6",font=font(26),fill=(100,116,139))
    im.save(f"video/slide{i}.png")
im=Image.new("RGB",(1024,1024),(11,18,32)); d=ImageDraw.Draw(im)
# mix nodes: three dots with shuffled paths
import math
for cx,cy in [(300,300),(512,220),(724,300),(400,520),(624,520)]:
    d.ellipse([cx-55,cy-55,cx+55,cy+55],fill=(13,148,136),outline=(45,212,191),width=8)
for a,b in [((300,300),(512,220)),((512,220),(724,300)),((300,300),(624,520)),((724,300),(400,520)),((400,520),(624,520))]:
    d.line([a,b],fill=(45,212,191),width=10)
d.text((512,760),"QuietRPC",font=font(84),fill=(230,237,243),anchor="mm")
d.text((512,860),"RPC VIA MIXNET",font=font(44),fill=(45,212,191),anchor="mm")
im.save("logo.png"); im.save("public/logo.png")
with open("video/list.txt","w") as f:
    for i in range(6): f.write(f"file 'slide{i}.png'\nduration 4.5\n")
    f.write("file 'slide5.png'\n")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","video/list.txt","-vf","fps=30,format=yuv420p","-c:v","libx264","video/quietrpc-pitch.mp4"],check=True,capture_output=True)
import shutil; shutil.copy("video/quietrpc-pitch.mp4","public/quietrpc-pitch.mp4")
print("video+logo ok")
