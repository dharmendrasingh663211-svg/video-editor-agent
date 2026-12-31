import wave,numpy as np,json
from faster_whisper import WhisperModel
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
w=wave.open('/home/user/work9/voice_cut16.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
L=len(x)/16000;out=[];a=0.0
while a<L:
    b=min(L,a+10)
    seg=np.concatenate([np.zeros(8000,np.float32),x[int(a*16000):int(b*16000)],np.zeros(8000,np.float32)])
    r,_=m.transcribe(seg,language='hi',task='transcribe',beam_size=5,word_timestamps=True,condition_on_previous_text=False,initial_prompt="आज है 31 दिसंबर, content creation, social media, followers, workshop, AI.")
    ws=[(round(a+q.start-0.5,2),round(a+q.end-0.5,2),q.word.strip()) for s in r for q in s.words]
    out+= [w for w in ws if a<=w[0]<a+9 or (b>=L)]
    a+=9
json.dump(out,open('/home/user/work9/wcut.json','w'),ensure_ascii=False)
print(len(out)); print(' '.join(w[2] for w in out)[:3000])
