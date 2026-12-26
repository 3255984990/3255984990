# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont

HEI = "C:/Windows/Fonts/simhei.ttf"
def F(s): return ImageFont.truetype(HEI, s)

BLUE=(31,78,121); LBLUE=(221,235,247); GREY=(90,90,90); LGREY=(242,242,242)
ORANGE=(192,80,77); GREEN=(84,130,53); DARK=(40,40,40); RED=(176,54,54)

def canvas(w,h,bg=(255,255,255)):
    im=Image.new("RGB",(w,h),bg); return im, ImageDraw.Draw(im)

def text_mid(d,cx,y,s,size,color=(40,40,40)):
    f=F(size); w=d.textlength(s,font=f); d.text((cx-w/2,y),s,font=f,fill=color)

def rbox(d,x0,y0,x1,y1,fill=LBLUE,outline=BLUE,width=2,r=10):
    d.rounded_rectangle([x0,y0,x1,y1],radius=r,fill=fill,outline=outline,width=width)

im,d=canvas(1600,760)
text_mid(d,800,18,"代表性方法的定量结果",34,DARK)
# 左子图：mmNorm F-score
rbox(d,50,80,760,660,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,405,100,"非视距重建 3D F-score",22,BLUE)
base=560; maxh=380
def bar(cx,val,label,color,valtxt):
    h=val/100*maxh
    d.rectangle([cx-70,base-h,cx+70,base],fill=color,outline=DARK,width=1)
    text_mid(d,cx,base-h-34,valtxt,26,DARK)
    text_mid(d,cx,base+16,label,20,DARK)
bar(280,96,"mmNorm",BLUE,"96%")
bar(540,78,"最优基线",ORANGE,"78%")
d.line([80,base-78/100*maxh,700,base-78/100*maxh],fill=GREY,width=1)
# 右子图：近场成像定位误差
rbox(d,840,80,1550,660,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,1195,100,"近场双侧成像定位误差",22,BLUE)
bars=[("受控场景",4.65),("办公室/书房",5.63),("走廊",5.98)]
for i,(lab,v) in enumerate(bars):
    cx=1010+i*150
    h=v/8*maxh
    d.rectangle([cx-55,base-h,cx+55,base],fill=GREEN,outline=DARK,width=1)
    text_mid(d,cx,base-h-30,str(v)+" cm",24,DARK)
    text_mid(d,cx,base+16,lab,18,DARK)
im.save("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/figs/fig2_clean.png")
print("clean png saved", im.size)
