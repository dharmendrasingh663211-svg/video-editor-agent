const {chromium}=require('playwright'); const {spawn}=require('child_process');
(async()=>{
 const [html,out,durS,fpsS]=process.argv.slice(2); const fps=+fpsS, dur=+durS, N=Math.round(dur*fps);
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
 await p.goto('file://'+html,{waitUntil:'domcontentloaded'}); await p.waitForTimeout(3000);
 await p.evaluate(()=>{document.documentElement.style.background='transparent';document.body.style.background='transparent';
   window.__clips=[...document.querySelectorAll('.clip')].map(e=>[e,+e.dataset.start,+e.dataset.duration]);});
 const ff=spawn('ffmpeg',['-v','error','-f','image2pipe','-framerate',String(fps),'-c:v','png','-i','-','-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-y',out],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<N;i++){ const t=i/fps;
   await p.evaluate(t=>{for(const [e,s,d] of window.__clips) e.style.display=(t>=s&&t<s+d)?'':'none'; window.__timelines.main.seek(t,false);},t);
   const buf=await p.screenshot({omitBackground:true,type:'png'});
   if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
   if(i%150==0) console.log('frame',i,'/',N);
 }
 ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('done');
})();
