#!/usr/bin/env python3
"""Measure camera swing: frames scaled to 320 px tall, phase correlation between
consecutive frames, shifts integrated, then the peak-to-peak horizontal and vertical
travel over 1 s and 2 s windows (median across windows). Usage: swing.py <mp4>..."""
import sys, subprocess, numpy as np, json

FF="/Users/garreth/pm-dashboard/node_modules/ffmpeg-static/ffmpeg"
import re
def frames(path, h=320):
    err = subprocess.run([FF,"-hide_banner","-i",path],capture_output=True,text=True).stderr
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5}).*?([\d.]+) fps", err)
    w0, h0, fps = int(m.group(1)), int(m.group(2)), float(m.group(3))
    w = int(round(w0*h/h0/2))*2
    raw = subprocess.run([FF,"-v","quiet","-i",path,"-vf",f"scale={w}:{h},format=gray","-f","rawvideo","-"],capture_output=True).stdout
    n = len(raw)//(w*h)
    return np.frombuffer(raw,np.uint8)[:n*w*h].reshape(n,h,w).astype(np.float32), fps

def shift(a, b):
    win = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    A = np.fft.fft2((a-a.mean())*win); B = np.fft.fft2((b-b.mean())*win)
    R = A*np.conj(B); R /= np.abs(R)+1e-6
    r = np.fft.ifft2(R).real
    y, x = np.unravel_index(np.argmax(r), r.shape)
    h, w = r.shape
    if y > h/2: y -= h
    if x > w/2: x -= w
    return x, y

def measure(path):
    f, fps = frames(path)
    dx = [0.0]; dy = [0.0]
    for i in range(1, len(f)):
        x, y = shift(f[i-1], f[i]); dx.append(x); dy.append(y)
    px = np.cumsum(dx); py = np.cumsum(dy)
    out = {}
    for secs in (1, 2):
        n = int(round(fps*secs)); hx=[]; hy=[]
        for s in range(0, len(px)-n, max(1,n//2)):
            hx.append(np.ptp(px[s:s+n])); hy.append(np.ptp(py[s:s+n]))
        out[f"{secs}s"] = (float(np.median(hx)), float(np.median(hy)))
    return out, len(f), fps

for p in sys.argv[1:]:
    o, n, fps = measure(p)
    print(f"{p}: {n} frames @ {fps:.1f}  horiz 1s/2s = {o['1s'][0]:.1f}/{o['2s'][0]:.1f} px   vert 1s/2s = {o['1s'][1]:.1f}/{o['2s'][1]:.1f} px")
