import * as THREE from 'three';
import {createPlaybackController} from './playback.js';
import {OrbitControls} from './vendor/OrbitControls.js';
const COLORS={verified:0x36b878,failed:0xe85b70,review:0xd8a43c,unavailable:0x8593a7};
export function createVehicleRenderer(bridge,root=document.getElementById('explorer')){
 // Scoped controls allow independent source/target scenes within one Streamlit iframe.
 for(const node of root.querySelectorAll('[id]'))node.dataset.control??=node.id;
 const element=id=>id==='explorer'?root:root.querySelector(`[data-control="${id}"]`);

 const started=performance.now(),viewport=element('viewport');
 const renderer=new THREE.WebGLRenderer({antialias:true,alpha:true,powerPreference:'low-power'});
 renderer.setPixelRatio(Math.min(devicePixelRatio||1,1.5));renderer.setClearColor(0x101c2c,0);renderer.outputColorSpace=THREE.SRGBColorSpace;viewport.prepend(renderer.domElement);
 const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(40,1,.1,80),controls=new OrbitControls(camera,renderer.domElement);
 controls.target.set(0,.7,0);controls.minDistance=3.4;controls.maxDistance=16;controls.maxPolarAngle=Math.PI*.95;controls.enableDamping=false;controls.listenToKeyEvents(viewport);
 scene.add(new THREE.HemisphereLight(0xe0f5ff,0x223448,2.5));const light=new THREE.DirectionalLight(0xffffff,2.2);light.position.set(4,7,3);scene.add(light);
 const grid=new THREE.GridHelper(12,24,0x436079,0x26384b);grid.position.y=-.03;scene.add(grid);
 const signalRoutes=new THREE.Group(),runtimeMarks=new THREE.Group();scene.add(signalRoutes,runtimeMarks);
 const decorative=new THREE.Group(),body=new THREE.Group(),nodes=new THREE.Group(),links=new THREE.Group();scene.add(decorative,body,nodes,links);
 const make=(geometry,color,opacity=1)=>new THREE.Mesh(geometry,new THREE.MeshStandardMaterial({color,roughness:.58,metalness:.25,transparent:opacity<1,opacity,depthWrite:opacity===1}));
 const chassis=make(new THREE.BoxGeometry(4.75,.12,1.74),0x596d82);chassis.position.y=.32;decorative.add(chassis);
 const interior=make(new THREE.BoxGeometry(1.75,.2,1.3),0x273b50);interior.position.y=.65;decorative.add(interior);
 for(const x of [-1.6,1.6])for(const z of [-.95,.95]){const wheel=make(new THREE.CylinderGeometry(.43,.43,.28,20),0x14202c);wheel.rotation.x=Math.PI/2;wheel.position.set(x,.43,z);decorative.add(wheel);const rim=make(new THREE.CylinderGeometry(.25,.25,.295,12),0x9eafbd);rim.rotation.x=Math.PI/2;rim.position.copy(wheel.position);decorative.add(rim);}
 const shape=new THREE.Shape();shape.moveTo(-2.5,.48);for(const p of [[-2.4,.9],[-1.35,1.02],[-.7,1.6],[.9,1.6],[1.6,1.02],[2.4,.85],[2.5,.48]])shape.lineTo(...p);shape.closePath();
 const shell=make(new THREE.ExtrudeGeometry(shape,{depth:1.6,bevelEnabled:true,bevelSize:.06,bevelThickness:.06,bevelSegments:2,steps:1}),0x7694ad,.25);shell.position.z=-.8;body.add(shell);
 for(const z of [-.81,.81]){const s=new THREE.Shape();s.moveTo(-1.15,1.06);s.lineTo(-.65,1.52);s.lineTo(.84,1.52);s.lineTo(1.38,1.06);s.closePath();const glass=make(new THREE.ShapeGeometry(s),0x6bd4e9,.35);glass.material.side=THREE.DoubleSide;glass.position.z=z;body.add(glass);}
 const raycaster=new THREE.Raycaster(),mouse=new THREE.Vector2(),selection=new THREE.Box3Helper(new THREE.Box3(),0x22d3ee);scene.add(selection);selection.visible=false;
 const objects=new Map(),lineObjects=[],changeObjects=new Map();let payload=null,selected=null,signature=null,frames=0,firstFrameMs=null,disposed=false,applyingCamera=false,showingChanges=true;
 function render(){if(disposed||document.hidden)return;frames++;renderer.render(scene,camera);if(firstFrameMs===null)firstFrameMs=performance.now()-started;}
 function resize(){const w=viewport.clientWidth,h=viewport.clientHeight;if(!w||!h)return;renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();render();}
 function preset(value){const p={front:[8,2,0],rear:[-8,2,0],side:[0,2,8],top:[0,9,.01],iso:[6,4.2,6]};camera.position.fromArray(p[value]||p.iso);controls.target.set(0,.7,0);controls.update();render();}
 function release(group){for(const child of [...group.children]){child.traverse(o=>{o.geometry?.dispose();if(o.material)for(const m of Array.isArray(o.material)?o.material:[o.material]){m.map?.dispose();m.dispose();}});group.remove(child);}}
 function runtimeLabel(id){const replayState=replay.state(),event=replayState.states[id];return event?` · Recorded ${event.state} @ ${event.time} · signal ${JSON.stringify(event.signal)}`:replayState.available?' · Runtime unassessed (no recorded events for this entity)':'';}
 function present(id,notify=false){if(!objects.has(id))return;const previous=selected;selected=id;const object=objects.get(id);selection.box.setFromObject(object);selection.visible=object.visible;const node=payload.nodes.find(n=>n.id===id);element('selection').textContent=`${node.id} · ${node.kind} · ${node.status_text}${node.change_state&&node.change_state!=='unchanged'?' · '+node.change_state:''}${runtimeLabel(id)}`;for(const b of root.querySelectorAll('.component'))b.setAttribute('aria-selected',String(b.dataset.id===id));render();if(notify&&id!==previous)bridge.select(id);}
 function layout(){if(!payload)return;const amount=Number(element('explode').value),layer=element('layer').value,mechanics=element('mechanical').checked,electronics=element('electronics').checked;let shown=0;
  for(const n of payload.nodes){const o=objects.get(n.id),m=['assembly','mechanical_part'].includes(n.kind),e=['hardware','software'].includes(n.kind);o.position.fromArray(n.position);o.position.addScaledVector(new THREE.Vector3(n.position[0]||.3,.5,n.position[2]||.3).normalize(),amount);o.visible=(m?mechanics:e?electronics:true)&&(layer==='mechanical'?m:layer==='ecu'?e:true);if(!showingChanges&&n.present_in_view===false)o.visible=false;if(o.visible)shown++;const wire=changeObjects.get(n.id);if(wire){wire.position.copy(o.position);wire.visible=o.visible&&showingChanges;}}
  body.visible=element('body').checked;body.position.y=amount*.45;for(const o of body.children){o.material.opacity=Number(element('opacity').value);o.material.transparent=true;o.material.depthWrite=false;}
  links.visible=element('connections').checked||layer==='dependencies';for(const line of lineObjects){const a=objects.get(line.userData.source),b=objects.get(line.userData.target);line.visible=a.visible&&b.visible;line.geometry.setFromPoints([a.position,b.position]);line.material.color.setHex(selected===line.userData.source||selected===line.userData.target?0x22d3ee:0x67849b);}
  const notice=element('notice');notice.hidden=shown>0;notice.textContent='No modeled components in this layer. Decorative geometry has no engineering metadata.';if(selected)present(selected);replay.refresh();render();}
 function list(){const q=element('search').value.toLowerCase(),container=element('components');container.replaceChildren();for(const n of payload.nodes){if(!`${n.id} ${n.name} ${n.kind}`.toLowerCase().includes(q))continue;const b=document.createElement('button');b.type='button';b.className='component';b.role='option';b.dataset.id=n.id;b.textContent=`${n.id} · ${n.status}${n.change_state&&n.change_state!=='unchanged'?' · '+n.change_state:''}`;b.title=n.status_text;b.setAttribute('aria-selected',String(n.id===selected));b.addEventListener('click',()=>present(n.id,true));container.append(b);}}
 function update(data,id,showChanges=true){payload=data;showingChanges=showChanges;const next=data.fingerprint+'|'+data.variant_id+'|'+(data.view_id||'')+'|'+showChanges;if(next!==signature){signature=next;release(nodes);release(links);objects.clear();lineObjects.length=0;changeObjects.clear();
   for(const n of data.nodes){const g=n.kind==='software'?new THREE.SphereGeometry(.12,12,8):n.kind==='hardware'?new THREE.BoxGeometry(.38,.23,.33):new THREE.OctahedronGeometry(.17);const mesh=make(g,COLORS[n.status]??COLORS.unavailable);mesh.userData.recordId=n.id;
    if(n.present_in_view===false){mesh.material.opacity=.16;mesh.material.transparent=true;mesh.material.depthWrite=false;}
    if(n.change_state&&n.change_state!=='unchanged'){
     const colors={modified:0xd8a43c,added:0x36b878,removed:0xe85b70,'potentially affected':0xd8a43c,'unknown/unassessed':0x8593a7};
     const wire=new THREE.LineSegments(new THREE.EdgesGeometry(g),new THREE.LineDashedMaterial({color:colors[n.change_state]||0x8593a7,dashSize:n.change_state==='removed'?.06:2,gapSize:.035}));
     wire.scale.setScalar(1.15);wire.computeLineDistances();nodes.add(wire);changeObjects.set(n.id,wire);
    }
mesh.position.fromArray(n.position);nodes.add(mesh);objects.set(n.id,mesh);}
   for(const edge of data.edges){const a=edge.source[1],b=edge.target[1];if(!objects.has(a)||!objects.has(b))continue;const line=new THREE.Line(new THREE.BufferGeometry().setFromPoints([objects.get(a).position,objects.get(b).position]),new THREE.LineBasicMaterial({color:0x67849b,transparent:true,opacity:.6}));line.userData={source:a,target:b};links.add(line);lineObjects.push(line);}element('search').value='';}
  selected=objects.has(id)?id:data.nodes[0]?.id;list();layout();if(selected)present(selected);resize();}
 function hit(event){const b=renderer.domElement.getBoundingClientRect();mouse.set((event.clientX-b.left)/b.width*2-1,-(event.clientY-b.top)/b.height*2+1);raycaster.setFromCamera(mouse,camera);return raycaster.intersectObjects([...objects.values()].filter(n=>n.visible),false)[0]?.object;}
 let down=null;renderer.domElement.addEventListener('pointerdown',e=>{down=[e.clientX,e.clientY];});renderer.domElement.addEventListener('pointerup',e=>{if(down&&Math.hypot(e.clientX-down[0],e.clientY-down[1])<6){const o=hit(e);if(o)present(o.userData.recordId,true);}down=null;});
 renderer.domElement.addEventListener('pointermove',e=>{const o=hit(e),tip=element('tooltip');tip.hidden=!o;if(o){const n=payload.nodes.find(n=>n.id===o.userData.recordId);tip.textContent=`${n.id}\n${n.kind} · ${n.status_text}${n.change_state&&n.change_state!=='unchanged'?' · '+n.change_state:''}${runtimeLabel(n.id)}`;const b=viewport.getBoundingClientRect();tip.style.left=Math.max(0,Math.min(e.clientX-b.left+10,b.width-220))+'px';tip.style.top=Math.min(e.clientY-b.top+12,b.height-65)+'px';}});renderer.domElement.addEventListener('pointerleave',()=>{element('tooltip').hidden=true;});
 renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();replay.pause();element('notice').hidden=false;element('notice').textContent='WebGL context lost. Reload to restore 3D; record selection remains available.';});
 function applyCamera(value){
  if(!value||![value.position,value.target].every(v=>Array.isArray(v)&&v.length===3&&v.every(Number.isFinite)))return;
  applyingCamera=true;
  try{if(['iso','front','rear','side','top'].includes(value.preset))element('camera').value=value.preset;camera.position.fromArray(value.position);controls.target.fromArray(value.target);controls.update();render();}
  finally{applyingCamera=false;}
 }
 controls.addEventListener('change',()=>{render();if(!applyingCamera)bridge.camera?.({position:camera.position.toArray(),target:controls.target.toArray(),preset:element('camera').value});});element('camera').addEventListener('change',e=>preset(e.target.value));element('reset').addEventListener('click',()=>{element('camera').value='iso';preset('iso');});
 element('expand').addEventListener('click',()=>{element('explorer').classList.toggle('expanded');element('expand').textContent=element('explorer').classList.contains('expanded')?'Collapse view':'Expand view';resize();bridge.height();});
 for(const id of ['layer','body','opacity','mechanical','electronics','connections','explode'])element(id).addEventListener('input',layout);element('search').addEventListener('input',list);

 function paintPlayback(frame,time,routes){
  release(signalRoutes);release(runtimeMarks);
  for(const n of payload?.nodes||[]){const event=frame?.states[n.id],object=objects.get(n.id);if(!object)continue;
   const color=event?({INITIALIZING:COLORS.review,READY:COLORS.verified,ACTIVE:COLORS.verified,FAILED:COLORS.failed,DEGRADED:COLORS.review}[event.state]??COLORS.unavailable):(COLORS[n.status]??COLORS.unavailable);
   object.material.color.setHex(color);
   if(event&&object.visible&&['INITIALIZING','FAILED','DEGRADED'].includes(event.state)){
    const mark=new THREE.Box3Helper(new THREE.Box3().setFromObject(object),color);mark.material.depthTest=false;mark.material.transparent=true;mark.material.opacity=.95;mark.renderOrder=20;runtimeMarks.add(mark);
   }
  }
  if(frame&&routes)for(const evidence of frame.signals){
   const route=evidence.network_path.map(id=>objects.get(id));if(route.some(object=>!object||!object.visible))continue;
   const line=new THREE.Line(new THREE.BufferGeometry().setFromPoints(route.map(object=>object.position)),new THREE.LineBasicMaterial({color:0x22d3ee,transparent:true,opacity:.95,depthTest:false}));
   line.userData.evidenceId=evidence.evidence_id;signalRoutes.add(line);
  }
  if(selected)present(selected);render();
 }
 const replay=createPlaybackController({element,onFrame:paintPlayback,onSelect:id=>present(id,true)});
 const observer=new ResizeObserver(resize);observer.observe(viewport);document.addEventListener('visibilitychange',render);window.addEventListener('pagehide',()=>{disposed=true;replay.dispose();observer.disconnect();controls.dispose();for(const g of [nodes,links,body,decorative,signalRoutes,runtimeMarks])release(g);renderer.dispose();},{once:true});
 const state=()=>({webgl:true,playback:replay.state(),signalHighlights:signalRoutes.children.map(line=>line.userData.evidenceId),viewId:payload?.view_id,overlayEnabled:showingChanges,selectedId:selected,cameraPreset:element('camera').value,camera:camera.position.toArray(),target:controls.target.toArray(),frames,firstFrameMs,triangles:renderer.info.render.triangles,pixelRatio:renderer.getPixelRatio(),nodes:payload?.nodes.map(n=>{const o=objects.get(n.id),p=o.position.clone().project(camera),b=renderer.domElement.getBoundingClientRect();return{id:n.id,status:n.status,changeState:n.change_state||'unchanged',runtimeState:replay.state().states[n.id]?.state||n.runtime_state||null,outlineVisible:changeObjects.get(n.id)?.visible||false,present:n.present_in_view!==false,differences:n.differences?.length||0,visible:o.visible,fill:'#'+o.material.color.getHexString(),position:o.position.toArray(),screen:[b.left+(p.x+1)*b.width/2,b.top+(1-p.y)*b.height/2]};}),bodyVisible:body.visible,opacity:shell.material.opacity,explosion:Number(element('explode').value),connectionsVisible:links.visible});
 preset('iso');if(!bridge.secondary)window.vehicle3dDiagnostics=state;return{update,resize,state,applyCamera,setPlayback:data=>replay.update(data)};
}
