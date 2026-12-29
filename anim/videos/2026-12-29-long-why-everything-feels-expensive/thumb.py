import os,sys; os.environ['FULLFRAME_WIDE']='1'; sys.argv=['film.py','none']; os.environ['TIMING']='/root/work/lf29/fake_lines.json'
exec(open('/root/work/lf29/film.py').read().split("if __name__=='__main__':")[0])
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(s); bg(c,0,fy=1000); glow(c,1450,380,700,(1,.85,.6),.35)
tops=stairs(c,960,1000,[80]*5,1,wd=170); x,y=tops[-1]; shopbag(c,x-20,y,.85,1,0,rot=-.04)
line(c,[(x-140,y-270),(x-230,y-200)],DK,5); c.save(); c.translate(x-330,y-170); c.rotate(.18); box(c,-150,-60,300,120,RED,18); txt(c,'+₹3,523',0,24,64,(1,1,1),'Anton',False); c.restore()
big(c,'WHY SO',470,300,190,(1,1,1),DK,p=1); big(c,'EXPENSIVE?',500,560,200,AM,DK,p=1)
txt(c,'same list · same shop',480,800,64,(1,1,1),'Inter Display',True,sh=4)
s.write_to_png('thumb_big.png'); import cv2; a=cv2.imread('thumb_big.png'); cv2.imwrite('thumb.png',cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA))
