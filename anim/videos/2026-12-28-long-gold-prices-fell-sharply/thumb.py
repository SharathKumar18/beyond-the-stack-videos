import os,sys; os.environ['FULLFRAME_WIDE']='1'; sys.argv=['film.py','none']; os.environ['TIMING']='/root/work/lf19/fake_lines.json'
exec(open('/root/work/lf19/film.py').read().split("if __name__=='__main__':")[0])
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(s); bg(c,0,floor=False,stars=True); glow(c,620,560,760,(1,.85,.45),.45)
goldbar(c,520,640,3.2,rot=-.18,shine=.7,cut=.32); slice_(c,700,860,2.8,300*.3,rot=.42)
line(c,[(780,420),(760,500),(800,560),(770,640)],(1,1,1),8,a=.8)
big(c,'GOLD',1540,330,250,(1,1,1),DK,p=1); big(c,'−29%',1540,640,300,RD,RDD,p=1)
txt(c,'WHY IT FELL',1540,890,80,AM,'Inter Display',True)
s.write_to_png('thumb_big.png'); import cv2; a=cv2.imread('thumb_big.png'); cv2.imwrite('thumb.png',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA))
