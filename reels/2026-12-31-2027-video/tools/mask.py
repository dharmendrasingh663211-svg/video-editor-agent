import subprocess, json, numpy as np, mediapipe as mp, sys
from mediapipe.tasks.python import vision, BaseOptions
K=json.load(open('/home/user/work9/keep_snap.json'))
expr='+'.join('gte(t\\,%.4f)*lt(t\\,%.4f)'%(a-0.005,b-0.005) for a,b in K)
W,H=640,360
dec=subprocess.Popen(['ffmpeg','-v','error','-i','/home/user/work9/dl/src.mov','-vf',"fps=30,select='%s',setpts=N/30/TB,scale=%d:%d,format=rgb24"%(expr,W,H),'-f','rawvideo','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','gray','-s','%dx%d'%(W,H),'-r','30','-i','-','-c:v','ffv1','-y','/home/user/work9/mask.mkv'],stdin=subprocess.PIPE)
o=vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='/home/user/work9/seg.tflite'),output_confidence_masks=True,running_mode=vision.RunningMode.VIDEO)
seg=vision.ImageSegmenter.create_from_options(o)
n=0; prev=None
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    im=np.frombuffer(b,np.uint8).reshape(H,W,3)
    m=seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=im),int(n*1000/30)).confidence_masks[0].numpy_view()[:,:,0]
    if prev is not None: m=0.6*m+0.4*prev   # temporal smoothing
    prev=m
    enc.stdin.write((np.clip(m,0,1)*255).astype(np.uint8).tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
