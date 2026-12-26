# -*- coding: utf-8 -*-
import math, numpy as np
from PIL import Image, ImageDraw, ImageFont

D = "C:/Users/Administrator/Documents/deepseek-harness/default-workspace/figs"
HEI = "C:/Windows/Fonts/simhei.ttf"
def F(s): return ImageFont.truetype(HEI, s)

BLUE=(31,78,121); LBLUE=(221,235,247); GREY=(90,90,90); LGREY=(242,242,242)
ORANGE=(192,80,77); GREEN=(84,130,53); DARK=(40,40,40); RED=(176,54,54)

def canvas(w,h,bg=(255,255,255)):
    im=Image.new("RGB",(w,h),bg); return im, ImageDraw.Draw(im)

def text_c(d,x,y,s,size,color=(40,40,40),bold=True):
    d.text((x,y),s,font=F(size),fill=color)

def text_mid(d,cx,y,s,size,color=(40,40,40),bold=True):
    f=F(size); w=d.textlength(s,font=f); d.text((cx-w/2,y),s,font=f,fill=color)

def rbox(d,x0,y0,x1,y1,fill=LBLUE,outline=BLUE,width=2,r=10):
    d.rounded_rectangle([x0,y0,x1,y1],radius=r,fill=fill,outline=outline,width=width)

def arrow(d,x1,y1,x2,y2,color=BLUE,width=3,head=13):
    d.line([x1,y1,x2,y2],fill=color,width=width)
    a=math.atan2(y2-y1,x2-x1)
    for da in (math.radians(150),math.radians(-150)):
        d.line([x2,y2,x2+head*math.cos(a+da),y2+head*math.sin(a+da)],fill=color,width=width)

def radar(d,x,y,label="毫米波雷达"):
    rbox(d,x-8,y-22,x+8,y+22,fill=(230,240,248),outline=BLUE,width=2,r=5)
    d.line([x-8,y+6,x+8,y+6],fill=BLUE,width=2)
    d.ellipse([x-4,y+8,x+4,y+16],fill=BLUE)
    text_mid(d,x,y+34,label,20,BLUE)

def dot(d,x,y,r,color):
    d.ellipse([x-r,y-r,x+r,y+r],fill=color)

# ================= 图1 核心问题（2x2） =================
im,d=canvas(1600,1010)
text_mid(d,800,20,"复杂场景下毫米波雷达三维感知面临的主要问题",38,DARK)
panels=[(40,80,780,490),(820,80,1560,490),(40,520,780,930),(820,520,1560,930)]
titles=["(a) 点云稀疏","(b) 镜面反射","(c) 多径干扰","(d) 遮挡 / 非视距"]
subs=["回波点数少，难以刻画物体形状与轮廓","光滑表面把信号反射到别处，回波能量丢失","反射路径引入虚假目标，定位出现偏移","目标被遮挡，只能借助多次反射间接观测"]

# (a) 稀疏点云
x0,y0,x1,y1=panels[0]; rbox(d,x0,y0,x1,y1,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,(x0+x1)//2,y0+18,titles[0],26,BLUE)
radar(d,x0+120,y0+240)
rbox(d,x0+430,y0+170,x0+690,y0+320,fill=LBLUE,outline=BLUE,width=3,r=10)  # 车体
d.rectangle([x0+560,y0+120,x0+650,y0+170],fill=LBLUE,outline=BLUE,width=3)  # 车顶
arrow(d,x0+150,y0+240,x0+430,y0+245,color=GREY,width=2)
import random
random.seed(1)
for _ in range(16):
    dot(d,x0+random.randint(430,690),y0+random.randint(160,330),3,GREY)
text_mid(d,(x0+x1)//2,y0+360,subs[0],20,DARK)
text_mid(d,(x0+x1)//2,y0+400,"点云密度低 → 直接重建难度大",19,ORANGE)

# (b) 镜面反射
x0,y0,x1,y1=panels[1]; rbox(d,x0,y0,x1,y1,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,(x0+x1)//2,y0+18,titles[1],26,BLUE)
radar(d,x0+120,y0+240)
d.line([x0+520,y0+120,x0+520,y0+360],fill=DARK,width=8)  # 镜面
text_mid(d,x0+520,y0+392,"光滑表面",18,DARK)
arrow(d,x0+150,y0+240,x0+512,y0+230,color=GREY,width=2)
arrow(d,x0+520,y0+225,x0+700,y0+110,color=ORANGE,width=3)  # 反射走
arrow(d,x0+520,y0+235,x0+710,y0+300,color=ORANGE,width=3)
text_mid(d,x0+360,y0+190,"入射波",17,GREY)
text_mid(d,x0+660,y0+90,"反射波（丢失）",17,ORANGE)
text_mid(d,(x0+x1)//2,y0+420,subs[1],20,DARK)

# (c) 多径
x0,y0,x1,y1=panels[2]; rbox(d,x0,y0,x1,y1,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,(x0+x1)//2,y0+18,titles[2],26,BLUE)
radar(d,x0+120,y0+240)
d.line([x0+80,y0+350,x1-40,y0+350],fill=GREY,width=6)  # 地面
text_mid(d,x1-160,y0+376,"地面/墙面",16,GREY)
# 真实目标
rbox(d,x0+430,y0+200,x0+560,y0+290,fill=LBLUE,outline=BLUE,width=3,r=8)
text_mid(d,x0+495,y0+245,"真实目标",16,BLUE)
# 直达
arrow(d,x0+150,y0+240,x0+430,y0+245,color=GREEN,width=2)
# 多径（反射）
arrow(d,x0+150,y0+240,x0+150,y0+345,color=ORANGE,width=2)
arrow(d,x0+150,y0+345,x0+495,y0+340,color=ORANGE,width=2)
arrow(d,x0+495,y0+340,x0+495,y0+292,color=ORANGE,width=2)
# 虚假目标
cx,cy=x0+640,y0+330
d.ellipse([cx-22,cy-22,cx+22,cy+22],outline=RED,width=3)
d.line([cx-22,cy,cx+22,cy],fill=RED,width=2)
text_mid(d,cx,cy+36,"虚假目标（鬼影）",16,RED)
text_mid(d,(x0+x1)//2,y0+430,subs[2],20,DARK)

# (d) 遮挡/NLOS
x0,y0,x1,y1=panels[3]; rbox(d,x0,y0,x1,y1,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,(x0+x1)//2,y0+18,titles[3],26,BLUE)
radar(d,x0+110,y0+250)
d.rectangle([x0+420,y0+150,x0+470,y0+350],fill=GREY)  # 遮挡墙
text_mid(d,x0+445,y0+376,"遮挡物",16,GREY)
# 目标在墙后
rbox(d,x0+580,y0+210,x0+700,y0+300,fill=LBLUE,outline=BLUE,width=3,r=8)
text_mid(d,x0+640,y0+255,"目标",16,BLUE)
d.line([x0+110,y0+90,x0+700,y0+90],fill=GREY,width=5)  # 天花板
# 反射路径
arrow(d,x0+140,y0+245,x0+140,y0+100,color=ORANGE,width=2)
arrow(d,x0+140,y0+100,x0+640,y0+100,color=ORANGE,width=2)
arrow(d,x0+640,y0+100,x0+640,y0+212,color=ORANGE,width=2)
# 遮挡线（虚线示意阻断）
d.line([x0+440,y0+245,x0+640,y0+245],fill=RED,width=3)
text_mid(d,(x0+x1)//2,y0+430,subs[3],20,DARK)
im.save(D+"/fig1_problems.png")
print("fig1 ok")

# ================= 图2 技术路线图 =================
im,d=canvas(1600,1240)
text_mid(d,800,20,"总体技术路线",38,DARK)
stages=[
 ("① 数据采集与系统设计","雷达频段/带宽/chirp 配置 · 多视角、多帧采集 · 实验平台搭建","输出：原始回波、采集平台"),
 ("② 数据预处理","点云去噪 · 坐标配准 · 时域/里程计融合 · 数据增强","输出：对齐、去噪后的点云"),
 ("③ 复杂场景成像","近场成像 · 合成孔径处理 · 非视距成像 · 点云密度提升","输出：三维点云 / 距离-方位-高度图像"),
 ("④ 点云增强","非相干积累 · 合成孔径积累 · 学习式多帧去噪 · 点云补全","输出：稠密、低噪点云"),
 ("⑤ 三维重构","形状重建 · 场景语义理解 · 深度学习重构网络","输出：物体/场景三维模型"),
 ("⑥ 实验验证与优化","室内/室外测试 · 精度/完整性/实时性/鲁棒性评估 · 场景适配","输出：评估报告、原型系统"),
]
y=70
W=1180; x0=210; H=150
for i,(t,c,o) in enumerate(stages):
    rbox(d,x0,y,x0+W,y+H,fill=LBLUE if i%2==0 else (233,242,236),outline=BLUE,width=2,r=14)
    text_c(d,x0+24,y+18,t,24,BLUE)
    text_c(d,x0+24,y+62,c,19,DARK)
    text_c(d,x0+24,y+98,o,17,ORANGE)
    if i<len(stages)-1:
        arrow(d,x0+W//2,y+H,x0+W//2,y+H+34,color=GREY,width=3)
    y+=H+34
# 右侧注释
rbox(d,60,70,190,70+6*H+5*34,fill=(255,248,235),outline=(200,160,60),width=2,r=12)
text_c(d,74,92,"真值与",18,DARK); text_c(d,74,118,"评价基准",18,DARK)
text_c(d,74,180,"LiDAR",16,DARK); text_c(d,74,206,"深度相机",16,DARK)
text_c(d,74,300,"Chamfer",15,DARK); text_c(d,74,326,"F-score",15,DARK)
text_c(d,74,352,"RMSE",15,DARK); text_c(d,74,378,"FPS",15,DARK)
im.save(D+"/fig2_route.png")
print("fig2 ok")

# ================= 图3 研究内容框架 =================
im,d=canvas(1600,760)
text_mid(d,800,20,"研究内容总体框架",36,DARK)
cols=[("基础与方案",[("① 技术现状分析","SAR/MIMO/近场/非视距/深度学习","梳理问题成因与现有对策")]),
      ("核心算法",[("② 采集与预处理","参数优化·多视角/多帧融合·去噪增强","为成像提供高质量输入"),
                   ("③ 复杂场景成像","近场·SAR·非视距·点云密度提升","恢复遮挡/多径下的结构信息"),
                   ("④ 三维重构","点云补全·形状重建·语义理解·网络","提升精度与完整性")]),
      ("系统与验证",[("⑤ 系统集成与实验验证","室内外测试·四维评估","原型系统+评估报告"),
                     ("⑥ 应用场景与优化","自动驾驶/机器人/室内感知适配","验证适用性并优化")])]
cw=480; gap=30; x=40; y0=90
for header,items in cols:
    rbox(d,x,y0,x+cw,y0+40,fill=BLUE,outline=BLUE,width=2,r=10)
    text_mid(d,x+cw//2,y0+8,header,24,(255,255,255))
    yy=y0+56
    for t,c,o in items:
        h=128
        rbox(d,x,yy,x+cw,yy+h,fill=LBLUE,outline=BLUE,width=2,r=10)
        text_c(d,x+16,yy+10,t,20,BLUE)
        text_c(d,x+16,yy+44,c,17,DARK)
        text_c(d,x+16,yy+80,o,16,ORANGE)
        yy+=h+16
    x+=cw+gap
im.save(D+"/fig3_contents.png")
print("fig3 ok")

# ================= 图4 点云增强示意 =================
im,d=canvas(1600,720)
text_mid(d,800,18,"点云增强效果示意（合成数据）",34,DARK)
def car_points(n, rng):
    # 3D box (车体) + 顶部 (驾驶舱)
    pts=[]
    body=[[0,3],[0,1],[0,1.1]]
    top=[[1.0,2.0],[0,1],[1.1,1.7]]
    def surf(b, n):
        pp=[]
        for _ in range(n):
            face=rng.integers(0,2)
            a=rng.uniform(b[0][0],b[0][1]); bb=rng.uniform(b[1][0],b[1][1]); cc=rng.uniform(b[2][0],b[2][1])
            if face==0: a=rng.choice([b[0][0],b[0][1]])
            elif face==1: bb=rng.choice([b[1][0],b[1][1]])
            else: cc=rng.choice([b[2][0],b[2][1]])
            pp.append([a,bb,cc])
        return pp
    p=surf(body,int(n*0.75))+surf(top,int(n*0.25))
    return np.array(p)
def proj(P, cx, cy, s=1.0):
    x,y,z=P[:,0],P[:,1],P[:,2]
    px=(x-1.5)*0.866-(z-0.85)*0.866
    py=(x-1.5)*0.5+(z-0.85)*0.5-y
    return cx+px*s, cy+py*s
rng=np.random.default_rng(7)
sparse=car_points(120,rng)+rng.normal(0,0.03,(120,3))
dense=car_points(1500,rng)+rng.normal(0,0.012,(1500,3))
# 左：稀疏
rbox(d,50,80,770,640,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,410,96,"原始点云（稀疏、含噪）",24,BLUE)
xs,ys=proj(sparse,400,380,120)
for a,b in zip(xs,ys): dot(d,a,b,4,RED)
text_mid(d,410,600,"点数少 · 形状残缺 · 噪声明显",18,DARK)
# 右：增强
rbox(d,830,80,1550,640,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,1190,96,"增强后点云（稠密、规整）",24,BLUE)
xs,ys=proj(dense,1190,380,120)
for a,b in zip(xs,ys): dot(d,a,b,1,GREEN)
text_mid(d,1190,600,"点数多 · 轮廓完整 · 噪声低",18,DARK)
im.save(D+"/fig4_densify.png")
print("fig4 ok")

# ================= 图5 精度对比（真实数据） =================
im,d=canvas(1600,760)
text_mid(d,800,18,"代表性方法的定量结果（引自原始文献）",34,DARK)
# 左子图：mmNorm F-score
rbox(d,50,80,760,660,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,405,100,"非视距重建 3D F-score（mmNorm, MobiSys 2025）",22,BLUE)
base=560; maxh=380
def bar(cx,val,label,color,valtxt):
    h=val/100*maxh
    d.rectangle([cx-70,base-h,cx+70,base],fill=color,outline=DARK,width=1)
    text_mid(d,cx,base-h-34,valtxt,26,DARK)
    text_mid(d,cx,base+16,label,20,DARK)
bar(280,96,"mmNorm",BLUE,"96%")
bar(540,78,"最优基线",ORANGE,"78%")
d.line([80,base-78/100*maxh,700,base-78/100*maxh],fill=GREY,width=1)
text_mid(d,405,660,"来源：文献[3]（Dodds 等，2025）",18,GREY)
# 右子图：近场成像定位误差
rbox(d,840,80,1550,660,fill=(250,250,250),outline=GREY,width=1,r=12)
text_mid(d,1195,100,"近场双侧成像定位误差（文献[8], arXiv 2026）",22,BLUE)
maxh=380; base=560; top=base-maxh
bars=[("受控场景",4.65),("办公室/书房",5.63),("走廊",5.98)]
for i,(lab,v) in enumerate(bars):
    cx=1010+i*150
    h=v/8*maxh
    d.rectangle([cx-55,base-h,cx+55,base],fill=GREEN,outline=DARK,width=1)
    text_mid(d,cx,base-h-30,str(v)+" cm",24,DARK)
    text_mid(d,cx,base+16,lab,18,DARK)
text_mid(d,1195,660,"来源：文献[8]（Wang 等，2026）",18,GREY)
im.save(D+"/fig5_metrics.png")
print("fig5 ok")

print("ALL FIGS DONE")
