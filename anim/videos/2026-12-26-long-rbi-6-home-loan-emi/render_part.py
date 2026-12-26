import sys,os,subprocess; os.environ['FULLFRAME_WIDE']='1'
sys.argv_saved=sys.argv; a,b,out=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
sys.argv=['film.py','none']; exec(open('/root/work/n1/film.py').read().split("if __name__=='__main__':")[0])
import cv2,cairo,numpy as np
P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','slow','-tune','animation','-crf','18','-profile:v','high','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H)
for i in range(int(round(a*30)),int(round(min(b,END)*30))):
    draw(cairo.Context(s),i/30); s.flush(); P.stdin.write(cv2.cvtColor(np.ndarray((H,W,4),np.uint8,s.get_data()),cv2.COLOR_BGRA2RGB).tobytes())
P.stdin.close(); assert P.wait()==0; print('done',out)
