#!/usr/bin/env python3
"""How much her face travels across the frame: skin-colour centroid in the top 60% of
each frame (frames scaled to 320 px tall), peak-to-peak travel over 1 s and 2 s windows,
median across windows. Usage: facedrift.py <mp4>..."""
import sys, subprocess, re, numpy as np
FF="/Users/garreth/pm-dashboard/node_modules/ffmpeg-static/ffmpeg"

def frames(path, h=320):
    err = subprocess.run([FF,"-hide_banner","-i",path],capture_output=True,text=True).stderr
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5}).*?([\d.]+) fps", err)
    w0, h0, fps = int(m.group(1)), int(m.group(2)), float(m.group(3))
    w = int(round(w0*h/h0/2))*2
    raw = subprocess.run([FF,"-v","quiet","-i",path,"-vf",f"scale={w}:{h},format=rgb24","-f","rawvideo","-"],capture_output=True).stdout
    n = len(raw)//(w*h*3)
    return np.frombuffer(raw,np.uint8)[:n*w*h*3].reshape(n,h,w,3).astype(np.int16), fps

def centroid(f):
    top = f[:int(f.shape[0]*0.6)]
    r,g,b = top[...,0],top[...,1],top[...,2]
    m = (r>95)&(g>40)&(b>20)&(r>g)&(r>b)&((r-g)>15)&((r-b)>15)
    ys,xs = np.nonzero(m)
    if len(xs)<50: return None
    return xs.mean(), ys.mean(), len(xs)

for p in sys.argv[1:]:
    f, fps = frames(p)
    cs = [centroid(x) for x in f]
    xs = np.array([c[0] if c else np.nan for c in cs]); ys = np.array([c[1] if c else np.nan for c in cs])
    w = f.shape[2]
    out=[]
    for secs in (1,2):
        n=int(round(fps*secs)); hx=[]; hy=[]
        for s in range(0,len(xs)-n,max(1,n//2)):
            a=xs[s:s+n]; b=ys[s:s+n]
            if np.isnan(a).mean()>0.3: continue
            hx.append(np.nanmax(a)-np.nanmin(a)); hy.append(np.nanmax(b)-np.nanmin(b))
        out.append((secs,np.median(hx),np.median(hy)))
    print(f"{p}: frame {w}x320, face x range over whole clip {np.nanmin(xs):.0f}-{np.nanmax(xs):.0f}; "
          + "  ".join(f"{s}s: horiz {hx:.1f} px ({hx/w*100:.0f}% of width), vert {hy:.1f} px" for s,hx,hy in out))
