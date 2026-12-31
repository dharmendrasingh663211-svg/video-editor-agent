import wave,numpy as np,json
from faster_whisper import WhisperModel
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
w=wave.open('/home/user/work9/d16.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
L=len(x)/16000;out=[];a=0.0
f=open('/home/user/work9/t2.txt','w')
while a<L:
    b=min(L,a+8)
    seg=np.concatenate([np.zeros(8000,np.float32),x[int(a*16000):int(b*16000)],np.zeros(8000,np.float32)])
    r,_=m.transcribe(seg,language='hi',beam_size=5,word_timestamps=True,condition_on_previous_text=False,initial_prompt="Hinglish video: 2027, goals, content creation, social media, followers, workshop, skills, AI.")
    ws=[(round(a+q.start-0.5,2),round(a+q.end-0.5,2),q.word.strip()) for s in r for q in s.words]
    f.write('%d %s\n'%(int(a),' '.join('%.2f:%s'%(t,wd) for t,_,wd in ws))); f.flush(); out.append([a,b,ws]); a+=7
json.dump(out,open('/home/user/work9/w2.json','w'),ensure_ascii=False)
