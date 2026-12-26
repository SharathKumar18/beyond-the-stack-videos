import os,sys; os.environ['FULLFRAME_WIDE']='1'; sys.path.insert(0,'/root/work/skill')
from engine.fullframe import *
import cairo
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(s); blit(c,CREAM)
# road across the bottom, red extra two years
box(c,0,700,1500,190,hexc('3B4250'),0); box(c,1500,700,420,190,RED,0)
for q in range(20): box(c,40+q*96,786,52,16,(1,1,1),4,.85)
line(c,[(1500,700),(1500,640)],DK,10); txt(c,'year 20',1500,620,52,DK,'Inter Display',True)
line(c,[(1860,890),(1860,420)],DK,14)
box(c,1694,416,166,128,DK,0)
for q in range(12): box(c,1697+(q%4)*40,419+(q//4)*40,40,40,DK if (q+q//4)%2 else (1,1,1),0)
house(c,380,700,1.35,hexc('F3E3C3'),hexc('D9553F'),TEAL)
big(c,'SAME EMI',1020,200,190,DK,(.02,.08,.07),p=1)
big(c,'+2 YEARS',1150,450,250,RED,(.35,.05,.05),p=1)
s.write_to_png('/root/work/n1/thumb_big.png')
import cv2; a=cv2.imread('/root/work/n1/thumb_big.png'); cv2.imwrite('/root/work/n1/thumb.png',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA))
