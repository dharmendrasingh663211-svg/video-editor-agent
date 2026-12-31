import numpy as np, wave
SR=48000; rng=np.random.default_rng(3)
def save(fn,x):
    x=x/np.max(np.abs(x))*0.8; s=np.stack([x,x],1)
    w=wave.open(fn,'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s*32767).astype(np.int16).tobytes()); w.close()
# whoosh: noise through moving resonant filter
n=int(0.7*SR); tt=np.arange(n)/SR; noise=rng.standard_normal(n)
fc=300+3500*np.sin(np.pi*tt/0.7)**2; y=np.zeros(n); a=b=0.0
for i in range(n):
    f=2*np.sin(np.pi*fc[i]/SR); a+=f*b; hp=noise[i]-a-0.6*b; b+=f*hp; y[i]=b
save('/home/user/work9/audio/whoosh.wav',y*np.sin(np.pi*tt/0.7)**1.5)
# cash ka-ching: click + two bell tones
n=int(1.2*SR); tt=np.arange(n)/SR; y=np.zeros(n)
y[:int(0.03*SR)]+=rng.standard_normal(int(0.03*SR))*np.exp(-np.arange(int(0.03*SR))/SR*150)*0.6
for st,f in [(0.06,2093),(0.06,2637),(0.16,3136),(0.16,4186)]:
    i=int(st*SR); m=n-i; u=np.arange(m)/SR
    y[i:]+=(np.sin(2*np.pi*f*u)+0.3*np.sin(2*np.pi*f*2.76*u))*np.exp(-u*5)*0.35
save('/home/user/work9/audio/cash.wav',y)
# pop
n=int(0.15*SR); tt=np.arange(n)/SR; f=900*np.exp(-tt*25)+300
save('/home/user/work9/audio/pop.wav',np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*30))
# rise (for workshop reveal)
n=int(1.4*SR); tt=np.arange(n)/SR; f=200+1200*(tt/1.4)**2
y=np.sin(2*np.pi*np.cumsum(f)/SR)*0.4+rng.standard_normal(n)*0.15*(tt/1.4)
save('/home/user/work9/audio/rise.wav',y*(tt/1.4)**1.5*np.minimum(1,(1.4-tt)/0.05))
