import json, wave, numpy as np
SR=48000; W='/home/user/work9/'; R='/home/user/video-editor-agent/reels/2026-12-31-2027-video/'
def rd(fn):
    w=wave.open(fn); n=w.getnchannels(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    return x.reshape(-1,n)
keep=json.load(open(W+'keep_snap.json'))
den=rd(W+'den.wav')[:,0]
fade=int(0.008*SR); parts=[]
for a,b in keep:
    s=den[int(a*SR):int(b*SR)].copy()
    if len(s)>2*fade:
        s[:fade]*=np.linspace(0,1,fade); s[-fade:]*=np.linspace(1,0,fade)
    parts.append(s)
voice=np.concatenate(parts); N=len(voice)
# voice loudness ~ -16 LUFS-ish: normalise RMS of active speech
act=np.abs(voice)>0.02; rms=np.sqrt(np.mean(voice[act]**2)); voice*=0.12/rms
voice=np.clip(voice,-0.98,0.98)
mus=rd(W+'audio/music.wav')[:N]
if len(mus)<N: mus=np.vstack([mus,np.zeros((N-len(mus),2),np.float32)])
# ducking envelope from voice
win=int(0.05*SR); env=np.sqrt(np.convolve(voice**2,np.ones(win)/win,'same'))
speech=(env>0.02).astype(np.float32)
k=int(0.35*SR); sm=np.convolve(speech,np.ones(k)/k,'same')
gain=0.16*(1-0.55*np.clip(sm*1.5,0,1))   # music lower under speech
mus=mus*gain[:,None]
out=np.stack([voice,voice],1)+mus
import subprocess
def ld(fn):
    b=subprocess.run(['ffmpeg','-v','error','-i',fn,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,np.float32).reshape(-1,2); return x/np.max(np.abs(x))*0.8
A=R+'assets/sfx/'
sfx={'whoosh':ld(A+'maximize_006.wav'),'pop':ld(A+'drop_002.wav'),'soft':ld(A+'drop_003.wav'),'cash':ld(A+'confirmation_001.wav')}
vol={'whoosh':0.30,'pop':0.22,'soft':0.22,'cash':0.20}
for t,n in json.load(open(R+'sfx.json')):
    i=int(t*SR); s=sfx[n]*vol[n]; j=min(N,i+len(s)); out[i:j]+=s[:j-i]
pk=np.max(np.abs(out)); out=out/pk*0.95 if pk>0.95 else out
w=wave.open(W+'mix.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
print(N/SR)
