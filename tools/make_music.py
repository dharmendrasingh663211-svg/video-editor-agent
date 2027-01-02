import numpy as np, wave, sys
SR=48000; BPM=92; beat=60/BPM; bar=4*beat
dur=float(sys.argv[1]); N=int(dur*SR); t=np.arange(N)/SR
L=np.zeros(N); R=np.zeros(N)
def n2f(n): return 440*2**((n-69)/12)
chords=[[57,60,64,69],[53,57,60,65],[48,52,55,60],[55,59,62,67]]  # Am F C G
rng=np.random.default_rng(7)
def add(sig,start,pan=0.0):
    i=int(start*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]; L[i:j]+=s*(1-pan)*0.5*2**0.5/1.4; R[i:j]+=s*(1+pan)*0.5*2**0.5/1.4
# pad: detuned saws softened, slow attack, per bar
def pad(notes,d):
    n=int(d*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for m in notes:
        for det in (-0.08,0.0,0.07):
            f=n2f(m-12)*2**(det/12)
            s+=np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt)+0.12*np.sin(6*np.pi*f*tt)
    env=np.minimum(1,tt/1.2)*np.minimum(1,(d-tt)/1.0)
    return s*env/len(notes)/3*0.22
def pluck(m,d=0.5,vol=0.12):
    n=int(d*SR); tt=np.arange(n)/SR; f=n2f(m)
    s=(np.sin(2*np.pi*f*tt)+0.4*np.sin(4*np.pi*f*tt)*np.exp(-tt*8))*np.exp(-tt*6)
    return s*vol
def kick():
    n=int(0.35*SR); tt=np.arange(n)/SR; f=50+90*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)*0.45
def hat():
    n=int(0.06*SR); s=rng.standard_normal(n); s=np.diff(np.concatenate([[0],s])); return s*np.exp(-np.arange(n)/SR*70)*0.05
def snap():
    n=int(0.18*SR); tt=np.arange(n)/SR; s=rng.standard_normal(n)*np.exp(-tt*28)*0.12+np.sin(2*np.pi*190*tt)*np.exp(-tt*30)*0.1; return s
def sub(m,d):
    n=int(d*SR); tt=np.arange(n)/SR; env=np.minimum(1,tt/0.05)*np.exp(-tt*1.2)
    return np.sin(2*np.pi*n2f(m-24)*tt)*env*0.22
nb=int(dur/bar)+1
for b in range(nb):
    st=b*bar; ch=chords[b%4]
    add(pad(ch,bar+1.0),st)
    sec=(b//8)%3   # sections: 0 light, 1 full, 2 full
    arp=[ch[0]+12,ch[2]+12,ch[1]+12,ch[3]+12]*2
    for k in range(8):
        add(pluck(arp[k],vol=0.09 if sec==0 else 0.11),st+k*beat/2,pan=(-0.4 if k%2 else 0.4))
    add(sub(ch[0],bar),st)
    if b>=2:
        for k in range(4):
            if k in (0,2) or (sec>0 and k==3 and b%2): add(kick(),st+k*beat)
            if k in (1,3) and sec>0: add(snap(),st+k*beat)
        for k in range(8):
            add(hat()*(1.0 if k%2 else 0.6),st+k*beat/2,pan=0.3)
mix=np.stack([L,R],1)
# gentle lowpass-ish smoothing + fade
k=np.ones(3)/3; mix[:,0]=np.convolve(mix[:,0],k,'same'); mix[:,1]=np.convolve(mix[:,1],k,'same')
fade=np.ones(N); fi=int(2*SR); fo=int(4*SR); fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo); mix*=fade[:,None]
mix/=np.max(np.abs(mix))*1.12
w=wave.open(sys.argv[2],'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
