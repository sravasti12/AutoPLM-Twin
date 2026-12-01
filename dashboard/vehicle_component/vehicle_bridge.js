/* Streamlit v1 protocol. Domain results arrive from Python; camera sync stays in this iframe. */
(()=>{
 const send=(type,payload={})=>window.parent.postMessage({isStreamlitMessage:true,type,...payload},"*");
 let latest=null,renderer=null,secondary=null,loading=null,identifiers=new Set(),sequence=0,comparing=false;
 const original=document.getElementById('explorer'),template=original.cloneNode(true);
 const height=()=>send("streamlit:setFrameHeight",{height:Math.ceil(document.body.scrollHeight+3)});
 const select=id=>{
  if(!identifiers.has(id))return;
  if(latest?.source_scene&&comparing){
   renderer?.update(latest.source_scene,id);secondary?.update(latest.scene,id);
  }
  send("streamlit:setComponentValue",{value:{id,event:++sequence},dataType:"json"});
 };
 const linked=()=>comparing&&document.getElementById('sync-cameras').checked;
 const camera=(from,value)=>{if(linked())(from==='source'?secondary:renderer)?.applyCamera(value);};
 function svgNode(svg){
  const root=new DOMParser().parseFromString(svg,'image/svg+xml').documentElement;
  const allowed=new Set(['svg','g','path','rect','text','circle','title','line']);
  for(const node of [root,...root.querySelectorAll('*')]){
   if(!allowed.has(node.localName)){node.remove();continue;}
   for(const attr of [...node.attributes])if(attr.name.toLowerCase().startsWith('on')||/href|style/i.test(attr.name))node.removeAttribute(attr.name);
  }
  return document.importNode(root,true);
 }
 function fallback(svg,message,source=null){
  original.hidden=true;if(secondary)document.getElementById('target-explorer').hidden=true;
  document.getElementById('comparison-controls').hidden=true;
  document.getElementById('fallback').hidden=false;
  document.getElementById('fallback-message').textContent=message;
  const vehicle=document.getElementById('vehicle');vehicle.replaceChildren();
  for(const [label,content] of source?[['Source configuration',source],['Target configuration',svg]]:[['',svg]]){
   if(label){const heading=document.createElement('h3');heading.textContent=label;vehicle.append(heading);}
   vehicle.append(svgNode(content));
  }
  height();
 }
 function caption(root,label){
  let title=root.querySelector('.comparison-heading');
  if(!title){title=document.createElement('div');title.className='comparison-heading';root.prepend(title);}
  title.textContent=label;
 }
 window.addEventListener('message',async event=>{
  if(event.source!==window.parent||event.data?.type!=='streamlit:render')return;
  latest=event.data.args||{};
  if(!latest.scene){
   identifiers=new Set([...new DOMParser().parseFromString(latest.svg||'<svg/>','image/svg+xml').querySelectorAll('[data-record]')].map(n=>n.getAttribute('data-record')));
   comparing=false;fallback(latest.svg||'<svg/>','Interactive 2D vehicle');return;
  }
  identifiers=new Set([...latest.scene.nodes,...(latest.source_scene?.nodes||[])].map(n=>n.id));
  try{
   if(!loading)loading=import('./vehicle3d.js');const module=await loading;
   if(!renderer)renderer=module.createVehicleRenderer({select,height,camera:v=>camera('source',v)},original);
   comparing=Boolean(latest.source_scene&&latest.comparison_mode==='Side-by-side');
   document.getElementById('comparison-grid').classList.toggle('comparing',comparing);
   document.getElementById('comparison-controls').hidden=!comparing;
   if(comparing&&!secondary){
    const root=template.cloneNode(true);root.id='target-explorer';
    for(const node of root.querySelectorAll('[id]')){node.dataset.control=node.id;node.id='target-'+node.id;}
    document.getElementById('comparison-grid').append(root);
    secondary=module.createVehicleRenderer({select,height,secondary:true,camera:v=>{if(secondary)camera('target',v);}},root);
   }
   renderer.update(comparing?latest.source_scene:latest.scene,latest.selected_id,comparing||!['Source','Migrated target'].includes(latest.comparison_mode));
   if(secondary){document.getElementById('target-explorer').hidden=!comparing;if(comparing)secondary.update(latest.scene,latest.selected_id);}
   renderer.setPlayback(comparing?null:latest.playback||null);
   caption(original,comparing?'Source configuration':latest.comparison_mode||'Configuration twin');
   if(comparing)caption(document.getElementById('target-explorer'),'Migrated target configuration');
   document.getElementById('fallback').hidden=true;original.hidden=false;
   renderer.resize();if(comparing){secondary.resize();if(linked())secondary.applyCamera({position:renderer.state().camera,target:renderer.state().target,preset:renderer.state().cameraPreset});}
   window.vehicle3dDiagnostics=()=>renderer.state();
   window.vehicleComparisonDiagnostics=()=>({sideBySide:comparing,linked:linked(),source:renderer.state(),target:comparing?secondary.state():null});
   height();
  }catch{
   fallback(latest.scene.fallback_svg,'3D unavailable (WebGL or local assets). Select records in the functional 2D fallback.',latest.source_scene?.fallback_svg);
   window.vehicle3dDiagnostics=()=>({webgl:false,fallback:true,ids:[...identifiers]});
  }
 });
 document.getElementById('sync-cameras').addEventListener('change',()=>{if(linked())secondary?.applyCamera({position:renderer.state().camera,target:renderer.state().target,preset:renderer.state().cameraPreset});});
 document.getElementById('vehicle').addEventListener('click',event=>{const marker=event.target.closest('[data-record]');if(marker)select(marker.dataset.record);});
 document.getElementById('vehicle').addEventListener('keydown',event=>{if(event.key==='Enter'||event.key===' '){const marker=event.target.closest('[data-record]');if(marker){event.preventDefault();select(marker.dataset.record);}}});
 new ResizeObserver(height).observe(document.body);send('streamlit:componentReady',{apiVersion:1});
})();
