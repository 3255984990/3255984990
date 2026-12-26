# -*- coding: utf-8 -*-
import math
from PIL import Image, ImageDraw, ImageFont

HEI = "C:/Windows/Fonts/simhei.ttf"
def F(s): return ImageFont.truetype(HEI, s)

NAVY=(31,78,121); DARK=(30,30,30); GREY=(95,95,95); WHITE=(255,255,255)
LBLUE=(235,241,247)

def canvas(w,h):
    im=Image.new("RGB",(w,h),WHITE); return im, ImageDraw.Draw(im)

def text_c(d,cx,y,s,size,color):
    f=F(size); w=d.textlength(s,font=f); d.text((cx-w/2,y),s,font=f,fill=color)

def text_l(d,x,y,s,size,color):
    f=F(size); d.text((x,y),s,font=f,fill=color)

def arrow(d,x1,y1,x2,y2,color,width=3,head=14):
    d.line([x1,y1,x2,y2],fill=color,width=width)
    a=math.atan2(y2-y1,x2-x1)
    for da in (math.radians(150),math.radians(-150)):
        d.line([x2,y2,x2+head*math.cos(a+da),y2+head*math.sin(a+da)],fill=color,width=width)

im,d=canvas(1600,1040)

# 顶部：研究目标
d.rectangle([100,30,1500,88], fill=NAVY)
text_c(d,800,45,"研究目标：复杂场景毫米波雷达精准成像与三维重构",24,WHITE)
arrow(d,800,88,800,116,NAVY,3)

stages = [
    ("数据采集","雷达参数配置 · 多视角/多帧采集"),
    ("预处理","去噪 · 配准 · 时域融合"),
    ("复杂场景成像","近场成像 · 合成孔径 · 非视距成像"),
    ("点云增强","非相干积累 · 多帧融合 · 点云去噪"),
    ("三维重构","点云补全 · 形状重建 · 语义理解"),
    ("实验验证","室内外测试 · 精度与实时性评估"),
]

y = 116
for i,(name,sub) in enumerate(stages):
    d.rectangle([300,y,1300,y+100], fill=WHITE, outline=NAVY, width=2)
    # 左侧细色条
    d.rectangle([300,y,310,y+100], fill=NAVY)
    text_l(d, 330, y+14, name, 24, NAVY)
    text_l(d, 330, y+56, sub, 17, GREY)
    if i < len(stages)-1:
        arrow(d, 800, y+100, 800, y+142, NAVY, 3)
    y += 142

# 底部：预期成果
arrow(d,800,925,800,955,NAVY,3)
d.rectangle([100,955,1500,1013], fill=NAVY)
text_c(d,800,970,"预期成果：成像与重构算法 · 原型系统 · 毕业论文",24,WHITE)

im.save("C:/Users/Administrator/Documents/deepseek-harness/default-workspace/figs/route_pro.png")
print("saved", im.size)
