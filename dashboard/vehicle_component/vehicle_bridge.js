/* Streamlit v1 protocol: SVG compatibility plus a typed engineering scene. */
(()=>{
const send=(type,payload={})=>window.parent.postMessage({isStreamlitMessage:true,type,...payload},"*");
let latest=null,renderer=null,loading=null,identifiers=new Set(),sequence=0;
const height=()=>send("streamlit:setFrameHeight",{height:Math.ceil(document.body.scrollHeight+3)});
const select=id=>{if(identifiers.has(id))send("streamlit:setComponentValue",{value:{id,event:++sequence},dataType:"json"});};
function fallback(svg,message){
 document.getElementById('explorer').hidden=true;document.getElementById('fallback').hidden=false;
 document.getElementById('fallback-message').textContent=message;
 const root=new DOMParser().parseFromString(svg,'image/svg+xml').documentElement,allowed=new Set(['svg','g','path','rect','text','circle','title','line']);
 for(const node of [root,...root.querySelectorAll('*')]){if(!allowed.has(node.localName)){node.remove();continue;}for(const attr of [...node.attributes])if(attr.name.toLowerCase().startsWith('on')||/href|style/i.test(attr.name))node.removeAttribute(attr.name);}
 document.getElementById('vehicle').replaceChildren(document.importNode(root,true));height();
}
window.addEventListener('message',async event=>{
 if(event.source!==window.parent||event.data?.type!=='streamlit:render')return;
 const args=event.data.args||{};latest=args;
 if(!args.scene){identifiers=new Set([...new DOMParser().parseFromString(args.svg||'<svg/>','image/svg+xml').querySelectorAll('[data-record]')].map(n=>n.getAttribute('data-record')));fallback(args.svg||'<svg/>','Interactive 2D vehicle');return;}
 identifiers=new Set(args.scene.nodes.map(n=>n.id));
 try{if(!loading)loading=import('./vehicle3d.js');const module=await loading;if(!renderer)renderer=module.createVehicleRenderer({select,height});renderer.update(latest.scene,latest.selected_id);document.getElementById('fallback').hidden=true;document.getElementById('explorer').hidden=false;renderer.resize();height();}
 catch{fallback(args.scene.fallback_svg,'3D unavailable (WebGL or local assets). Select records in the functional 2D fallback.');window.vehicle3dDiagnostics=()=>({webgl:false,fallback:true,ids:[...identifiers]});}
});
document.getElementById('vehicle').addEventListener('click',event=>{const marker=event.target.closest('[data-record]');if(marker)select(marker.dataset.record);});
document.getElementById('vehicle').addEventListener('keydown',event=>{if(event.key==='Enter'||event.key===' '){const marker=event.target.closest('[data-record]');if(marker){event.preventDefault();select(marker.dataset.record);}}});
new ResizeObserver(height).observe(document.body);send('streamlit:componentReady',{apiVersion:1});
})();
