/* A clock over Python-precomputed frames, not a simulation or engineering rule engine. */
export function createPlaybackController({element,onFrame,onSelect}) {
 let data=null,key=null,time=0,index=-1,playing=false,rate=1,request=null,last=null;
 const panel=element('playback-controls'),history=element('playback-history');
 function buttons(){element('playback-play').disabled=!data||playing;element('playback-pause').disabled=!playing;
  element('playback-status').textContent=!data?'Unavailable':playing?'Playing':time>=data.duration?'Playback ended':'Paused';}
 function renderHistory(frame){
  history.replaceChildren();
  for(const event of data.events.slice(0,frame.event_count)){
   const row=document.createElement('tr');
   for(const value of [event.time.toFixed(2),event.record_id,event.state,JSON.stringify(event.signal),event.evidence_id]){
    const cell=document.createElement('td');cell.textContent=value;row.append(cell);
   }
   const action=document.createElement('button');action.type='button';action.textContent='Inspect';
   action.setAttribute('aria-label',`Inspect ${event.record_id} at ${event.time}`);
   action.addEventListener('click',()=>{seek(event.time);onSelect(event.record_id);});
   const cell=document.createElement('td');cell.append(action);row.append(cell);history.append(row);
  }
 }
 function advance(value,force=false){
  if(!data)return;
  time=Math.min(data.duration,Math.max(0,value));
  let next=0;for(let i=0;i<data.frames.length;i++)if(data.frames[i].time<=time+1e-9)next=i;
  const changed=next!==index;index=next;const frame=data.frames[index];
  element('playback-time').textContent=`Model time ${time.toFixed(2)} / ${data.duration.toFixed(2)} · recorded events ${frame.event_count}/${data.events.length}`;
  element('playback-timeline').value=String(time);
  if(changed||force){renderHistory(frame);onFrame(frame,time,element('playback-routes').checked);}
 }
 function pause(){playing=false;if(request!==null)cancelAnimationFrame(request);request=null;last=null;buttons();}
 function tick(now){
  if(!playing)return;
  if(last!==null)advance(time+(now-last)/1000*rate);last=now;
  if(time>=data.duration){pause();return;}request=requestAnimationFrame(tick);
 }
 function play(){if(!data||playing)return;if(time>=data.duration)advance(0,true);playing=true;last=performance.now();buttons();request=requestAnimationFrame(tick);}
 function seek(value){pause();advance(Number(value),true);buttons();}
 function update(payload){
  if(!payload){if(data){pause();data=null;key=null;index=-1;onFrame(null,0,false);}panel.hidden=true;element('playback-history-wrap').hidden=true;return;}
  if(!Array.isArray(payload.frames)||!payload.frames.length||!Number.isFinite(payload.duration))throw new Error('Invalid recorded playback');
  panel.hidden=false;element('playback-history-wrap').hidden=false;
  const next=payload.recording_hash+'|'+payload.baseline_digest+'|'+payload.variant_id;
  if(next===key){advance(time,true);return;}
  pause();data=payload;key=next;index=-1;rate=1;element('playback-speed').value='1';
  element('playback-timeline').max=String(data.duration);element('playback-label').textContent=data.label;
  element('playback-provenance').textContent=`Recorded ${data.trace_id} · variant ${data.variant_id} · ${data.recording_hash}`;
  advance(0,true);buttons();
 }
 element('playback-play').addEventListener('click',play);
 element('playback-pause').addEventListener('click',pause);
 element('playback-restart').addEventListener('click',()=>seek(0));
 element('playback-timeline').addEventListener('input',event=>seek(event.target.value));
 element('playback-speed').addEventListener('change',event=>{const value=Number(event.target.value);if([.25,.5,1,2,4].includes(value)){rate=value;last=performance.now();}});
 element('playback-routes').addEventListener('change',()=>advance(time,true));
 const visibility=()=>{if(document.hidden)pause();};document.addEventListener('visibilitychange',visibility);
 return {update,pause,refresh:()=>{if(data)advance(time,true);},dispose:()=>{pause();document.removeEventListener('visibilitychange',visibility);data=null;},
  state:()=>({available:!!data,traceId:data?.trace_id,recordingHash:data?.recording_hash,time,playing,speed:rate,
   frameTime:data?.frames[index]?.time,eventCount:data?.frames[index]?.event_count||0,
   states:data?.frames[index]?.states||{},signals:data?.frames[index]?.signals||[]})};
}
