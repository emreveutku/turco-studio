#!/usr/bin/env python3
"""Generates the PLACEHOLDER hero loop: site/assets/audio/demo-loop.wav
16 s, 120 BPM, mono, 22050 Hz, 16-bit. Standard library only, fixed seed.
Replace with the real track (mp3 preferred) and change AUDIO_SRC in site/js/main.js."""
import wave, struct, math, random, os
SR=22050; BPM=120; BARS=8
BEAT=60/BPM; N=int(SR*BEAT*4*BARS)      # 8 bars x 2 s = 16 s
rnd=random.Random(7)
buf=[0.0]*N
def add(t0,sig):
    i0=int(t0*SR)
    for k,v in enumerate(sig):
        if i0+k<N: buf[i0+k]+=v
def kick():
    n=int(.32*SR); ph=0.0; out=[]
    for k in range(n):
        t=k/SR; f=45+110*math.exp(-t*38); ph+=2*math.pi*f/SR
        out.append(math.sin(ph)*math.exp(-t*9)*.95)
    return out
def clap():
    n=int(.20*SR); out=[]; lp=0.0
    for k in range(n):
        t=k/SR; x=rnd.uniform(-1,1); lp+=.55*(x-lp)
        e=sum(math.exp(-(t-d)*60) for d in (0,.012,.024) if t>=d)*.5+math.exp(-t*18)*.5
        out.append((x-lp*.3)*e*.38)
    return out
def hat(acc):
    n=int(.05*SR); out=[]; prev=0.0
    for k in range(n):
        x=rnd.uniform(-1,1); y=x-prev; prev=x
        out.append(y*math.exp(-k/SR*85)*.17*acc)
    return out
K,C=kick(),clap()
for bar in range(BARS):
    b0=bar*4*BEAT
    for beat in (0,2): add(b0+beat*BEAT,K)
    for beat in (1,3): add(b0+beat*BEAT,C)
    for e in range(8): add(b0+e*BEAT/2,hat(1.0 if e%2 else .6))
# sub-bass + soft pad: Am - F - C - G, two bars each pair
prog=[(55.0,[220.0,261.63,329.63]),(43.65,[174.61,220.0,261.63]),
      (65.41,[261.63,329.63,392.0]),(49.0,[196.0,246.94,293.66])]
for bar in range(BARS):
    root,chord=prog[bar//2%4]; t0=bar*4*BEAT; n=int(4*BEAT*SR)
    for k in range(n):
        t=k/SR
        env=min(t/.08,1)*min((4*BEAT-t)/.15,1)
        sub=math.sin(2*math.pi*root*t)*.34*(.65+.35*math.exp(-((t%BEAT))*3))
        pad=sum(math.sin(2*math.pi*f*t)+.4*math.sin(2*math.pi*f*1.004*t) for f in chord)*.028
        buf[int(t0*SR)+k]+=(sub+pad)*env
# loop-safe fade at both ends (a few ms), tail of last bar wraps on the downbeat
F=int(.004*SR)
for i in range(F):
    g=i/F; buf[i]*=g; buf[N-1-i]*=g
pk=max(abs(v) for v in buf); g=10**(-3/20)/pk
pcm=b''.join(struct.pack('<h',max(-32767,min(32767,int(v*g*32767)))) for v in buf)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'site','assets','audio','demo-loop.wav')
os.makedirs(os.path.dirname(out),exist_ok=True)
with wave.open(out,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
print(out,os.path.getsize(out),'bytes',N/SR,'s')
