import cv2, numpy as np, sys, random, math, glob, os
def build(w,h):
    yy,xx=np.mgrid[0:h,0:w]; v=1-0.55*(((xx-w/2)/(w/1.2))**2+((yy-h*0.45)/(h/1.1))**2)
    return np.clip(v,0,1).astype(np.float32)[...,None]
rnd=random.Random(3); DUST=[(rnd.uniform(0,1),rnd.uniform(0,1),rnd.uniform(8,30),rnd.uniform(15,45),rnd.uniform(0.6,2.2),rnd.uniform(0,6)) for _ in range(70)]
def post(im,t,V):
    h,w=im.shape[:2]
    small=cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA); hi=cv2.threshold(small,170,255,cv2.THRESH_TOZERO)[1]
    b=cv2.add(cv2.GaussianBlur(hi,(0,0),w/360),cv2.GaussianBlur(hi,(0,0),w/120)//2)
    im=cv2.add(im,cv2.resize(b,(w,h)))
    im=(im.astype(np.float32)*V).astype(np.uint8)
    dust=np.zeros_like(im)
    for x0,y0,vx,vy,r,ph in DUST:
        x=(x0*w+t*vx*w/1920)%w; y=(y0*h-t*vy*h/1080)%h
        a=min(1,t/1.0)*(0.3+0.3*math.sin(ph+t*2))*0.6
        c=(int(90*a),int(175*a),int(245*a)); cv2.circle(dust,(int(x),int(y)),max(1,int(r*1.5*w/1920)),c,-1,cv2.LINE_AA)
    return cv2.add(im,cv2.GaussianBlur(dust,(0,0),0.8))
if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True); V=None
    for f in sorted(glob.glob(src+'/r*.png')):
        n=int(os.path.basename(f)[1:5]); t=(n-1)/30
        im=cv2.imread(f)
        if V is None: V=build(im.shape[1],im.shape[0])
        cv2.imwrite(f'{dst}/p{n:04d}.png',post(im,t,V))
