/* Bygning: en 3D-model med lys, solafskærmning, varme og tilstedeværelse.
   Bygning(canvas, plan) -> {set, aim, room, start, stop}. Kræver three.min.js. */
function Bygning(cv,plan,opt={}){
const T=THREE,R=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:true,powerPreference:'high-performance'});
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.24;
const S=new T.Scene(),C=new T.PerspectiveCamera(24,1,1,140),M=new T.Group();S.add(M);
const mat=(c,r=.85,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,...o});
const m={wall:mat('#e9e7e2',.95),cut:mat('#4a4f52',.9),slab:mat('#b9b7b1',.95),oak:mat('#b08a63',.6),tile:mat('#a9adad',.45),carpet:mat('#7f8686',1),
 wood:mat('#9c7650',.55),white:mat('#f4f3f0',.5),dark:mat('#2e3335',.6),fab:mat('#6f8783',1),fab2:mat('#c9bfae',1),steel:mat('#c5cacb',.3,{metalness:.6}),
 leaf:mat('#5c7a55',.9),glass:new T.MeshStandardMaterial({color:'#cfe2ea',roughness:.05,metalness:.1,transparent:true,opacity:.16}),
 blind:mat('#d5d6d3',.5,{metalness:.25}),bus:mat('#3f9d5b',.5)};
const add=(g,ma,x,y,z,p=M,c=1,r=1)=>{const o=new T.Mesh(g,ma);o.position.set(x,y,z);o.castShadow=!!c;o.receiveShadow=!!r;p.add(o);return o};
const B=(w,h,d,ma,x,y,z,p,c)=>add(new T.BoxGeometry(w,h,d),ma,x,y+h/2,z,p,c);
const RB=(w,h,d,ma,x,y,z,p,r=.07)=>{r=Math.min(r,w/2.01,d/2.01,h/2.01);const s=new T.Shape(),a=w/2-r,b=d/2-r;s.absarc(a,b,r*.6,0,Math.PI/2);s.absarc(-a,b,r*.6,Math.PI/2,Math.PI);s.absarc(-a,-b,r*.6,Math.PI,1.5*Math.PI);s.absarc(a,-b,r*.6,1.5*Math.PI,2*Math.PI);
 const g=new T.ExtrudeGeometry(s,{depth:h-r*.8,bevelEnabled:true,bevelSize:r*.4,bevelThickness:r*.4,bevelSegments:3,curveSegments:5});g.rotateX(-Math.PI/2);return add(g,ma,x,y+r*.4,z,p)};
const cyl=(r,h,ma,x,y,z,p,r2=r)=>add(new T.CylinderGeometry(r2,r,h,28),ma,x,y+h/2,z,p);
const grp=(x,z,ry=0)=>{const g=new T.Group();g.position.set(x,0,z);g.rotation.y=ry*Math.PI/2;M.add(g);return g};
// møbler
const I={
 bord(g,w=1.6,d=.9){RB(w,.05,d,m.wood,0,.7,0,g,.04);for(const a of[-1,1])for(const b of[-1,1])cyl(.03,.7,m.wood,a*(w/2-.12),0,b*(d/2-.12),g)},
 stol(g){RB(.44,.06,.44,m.dark,0,.43,0,g);RB(.44,.42,.05,m.dark,0,.5,-.21,g,.03);for(const a of[-1,1])for(const b of[-1,1])cyl(.015,.43,m.dark,a*.18,0,b*.18,g)},
 spise(g,n=3){I.bord(g,n*.62+.1,.95);for(let i=0;i<n;i++)for(const b of[-1,1]){const s=new T.Group();s.position.set((i-(n-1)/2)*.62,0,b*.72);s.rotation.y=b>0?Math.PI:0;g.add(s);I.stol(s)}},
 sofa(g,w=2.3){RB(w,.36,.95,m.fab,0,.1,0,g,.12);RB(w,.42,.24,m.fab,0,.42,-.36,g,.12);for(const a of[-1,1])RB(.22,.5,.95,m.fab,a*(w/2-.11),.1,0,g,.12);RB(w/2-.26,.14,.66,m.fab,-w/4+.11,.45,.1,g,.1);RB(w/2-.26,.14,.66,m.fab,w/4-.11,.45,.1,g,.1)},
 sofabord(g){cyl(.42,.05,m.wood,0,.34,0,g);cyl(.05,.34,m.dark,0,0,0,g)},
 taeppe(g,w=3,d=2){B(w,.015,d,m.fab2,0,.01,0,g,0)},
 seng(g){RB(1.7,.26,2.1,m.wood,0,.05,0,g,.06);RB(1.62,.2,2,m.white,0,.3,0,g,.12);RB(1.66,.1,1.35,m.fab,0,.46,.33,g,.09);for(const a of[-1,1])RB(.66,.14,.42,m.white,a*.4,.5,-.72,g,.12);RB(1.8,.95,.08,m.wood,0,.05,-1.08,g,.05)},
 koekken(g,w=3.4){B(w,.86,.62,m.white,0,0,0,g);RB(w+.04,.05,.66,m.dark,0,.86,0,g,.03);B(.56,.01,.44,m.steel,w*.2,.915,0,g);cyl(.02,.28,m.steel,-w*.2,.9,-.2,g);for(let i=1;i<w/.6;i++)B(.008,.8,.01,m.cut,-w/2+i*.6,.03,.312,g,0)},
 oe(g,w=1.9){B(w,.88,.8,m.wood,0,0,0,g);RB(w+.1,.05,.95,m.white,0,.88,0,g,.03)},
 skab(g,w=1.8){B(w,1.25,.55,m.white,0,0,0,g);for(let i=1;i<w/.6;i++)B(.008,1.2,.01,m.cut,-w/2+i*.6,.02,.277,g,0)},
 bad(g){RB(1.1,.7,.5,m.wood,0,.12,0,g,.04);RB(.6,.12,.4,m.white,0,.82,0,g,.1)},
 toilet(g){RB(.38,.4,.56,m.white,0,0,.1,g,.14);RB(.4,.8,.18,m.white,0,0,-.24,g,.05)},
 brus(g){B(1.1,.03,1.1,m.white,0,.01,0,g);B(.03,1.25,1.1,m.glass,.55,0,0,g,0)},
 skriv(g){I.bord(g,1.5,.75);RB(.62,.36,.03,m.dark,0,.9,-.2,g,.02);cyl(.03,.15,m.steel,0,.75,-.2,g);RB(.42,.015,.15,m.white,0,.755,.1,g,.02);const s=new T.Group();s.position.z=.62;s.rotation.y=Math.PI;g.add(s);RB(.48,.08,.46,m.fab,0,.42,0,s);RB(.44,.5,.06,m.fab,0,.52,-.2,s,.04);cyl(.03,.42,m.dark,0,0,0,s);cyl(.26,.04,m.dark,0,0,0,s)},
 plante(g){cyl(.17,.36,m.fab2,0,0,0,g,.21);for(let i=0;i<9;i++){const l=add(new T.SphereGeometry(.2,10,8),m.leaf,Math.cos(i*2.4)*.17,.62+i*.065,Math.sin(i*2.4)*.17,g);l.scale.set(1,.55,.75);l.rotation.set(i,.7*i,.4)}},
 disk(g){B(2.6,1.05,.6,m.wood,0,0,0,g);RB(2.7,.05,.72,m.white,0,1.05,0,g,.03)},
 tavle(g){B(1.3,1.25,.22,m.steel,0,0,0,g);for(let r=0;r<2;r++)for(let i=0;i<7;i++)B(.12,.2,.03,m.white,-.48+i*.16,.72-r*.38,.12,g,0);B(.34,.22,.035,m.bus,.3,.12,.12,g,0)}
};
// konstruktion
const P=plan,H=2.6,CH=P.cut||1.25,x0=-P.w/2,z0=-P.d/2,x1=P.w/2,z1=P.d/2,th=.16;
B(P.w+.5,.3,P.d+.5,m.slab,0,-.32,0);
const wall=(ax,az,bx,bz,h,t=th)=>{const L=Math.hypot(bx-ax,bz-az),g=new T.Group();g.position.set((ax+bx)/2,0,(az+bz)/2);g.rotation.y=-Math.atan2(bz-az,bx-ax);M.add(g);B(L+t,h,t,m.wall,0,0,0,g);B(L+t+.004,.03,t+.004,m.cut,0,h,0,g,0)};
const blinds=[];
const outer=(o,len,wins,put)=>{const g=new T.Group();put(g);M.add(g);let p=-len/2-th/2;for(const w of[...wins,null]){const e=w?w.at-w.w/2:len/2+th/2;if(e>p)B(e-p,H,th,m.wall,(e+p)/2,0,0,g);if(w){B(w.w,w.sill,th,m.wall,w.at,0,0,g);B(w.w,H-w.head,th,m.wall,w.at,w.head,0,g);
  const hh=w.head-w.sill;B(w.w,hh,.02,m.glass,w.at,w.sill,0,g,0).receiveShadow=false;B(w.w+.02,.05,.2,m.dark,w.at,w.sill-.02,0,g);B(.05,hh,.07,m.dark,w.at-w.w/2+.02,w.sill,0,g);B(.05,hh,.07,m.dark,w.at+w.w/2-.02,w.sill,0,g);B(w.w,.05,.07,m.dark,w.at,w.head-.05,0,g);if(w.w>2)B(.04,hh,.06,m.dark,w.at,w.sill,0,g);
  const n=Math.round(hh/.105),sl=[];for(let i=0;i<n;i++){const s=B(w.w-.08,.012,.1,m.blind,w.at,w.head-.1,o*.1,g);s.rotation.x=.55*-o;sl.push(s)}blinds.push({r:w.r,sl,top:w.head-.08,h:hh});p=w.at+w.w/2}}B(len+th+.004,.03,th+.004,m.cut,0,H,0,g,0)};
outer(-1,P.w,P.back||[],g=>g.position.set(0,0,z0));
outer(-1,P.d,(P.left||[]).map(w=>({...w,at:-w.at})).sort((a,b)=>a.at-b.at),g=>{g.position.set(x0,0,0);g.rotation.y=Math.PI/2});
wall(x1,z0,x1,z1,.22);wall(x0,z1,x1,z1,.22);
for(const w of P.walls)wall(...w,CH,.11);
// rum
const glowT=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.45)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)})();
const plankT=(()=>{const c=document.createElement('canvas');c.width=512;c.height=512;const x=c.getContext('2d');for(let r=0;r<8;r++)for(let k=0;k<2;k++){const v=205+((r*37+k*61)%38);x.fillStyle=`rgb(${v},${v-4},${v-10})`;x.fillRect(k*256+((r%2)*120)-120,r*64,256,63);x.fillRect(k*256+((r%2)*120)+392,r*64,256,63);x.fillStyle='rgba(60,40,20,.35)';x.fillRect(0,r*64+63,512,1)}const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;return t})();
const rooms=P.rooms.map(r=>{const fm=(m[r.floor||'oak']).clone();if((r.floor||'oak')==='oak'){fm.map=plankT.clone();fm.map.repeat.set(r.w/2.6,r.d/2.6);fm.map.needsUpdate=true}
 const f=add(new T.PlaneGeometry(r.w,r.d),fm,r.x,.002,r.z,M,0);f.rotation.x=-Math.PI/2;
 const hm=new T.MeshBasicMaterial({color:'#ff7a3c',transparent:true,opacity:0,map:glowT,depthWrite:false}),h=add(new T.PlaneGeometry(r.w*1.05,r.d*1.05),hm,r.x,.02,r.z,M,0,0);h.rotation.x=-Math.PI/2;
 const L=(r.lamps||[[0,0]]).map(([a,b])=>{const g=grp(r.x+a,r.z+b);const y=r.pendel===0?2.25:1.95;cyl(.008,2.9-y,m.dark,0,y,0,g);const sh=cyl(.2,.16,m.dark,0,y-.05,0,g,.07);sh.castShadow=false;
  const bm=new T.MeshBasicMaterial({color:'#fff0d0'}),b0=add(new T.SphereGeometry(.085,16,12),bm,0,y-.05,0,g,0,0);
  const gm=new T.SpriteMaterial({map:glowT,color:'#ffc67a',transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false}),gl=new T.Sprite(gm);gl.position.y=y-.08;gl.scale.setScalar(1.7);g.add(gl);
  const s=new T.SpotLight('#ffcf94',0,6,1.12,.85,1.1);s.position.set(0,y,0);s.target.position.set(0,0,0);g.add(s,s.target);return{bm,gm,s}});
 return{...r,L,hm,cur:{lys:0,skaerm:0,varme:0},til:{lys:0,skaerm:0,varme:0}}});
for(const [k,x,z,ry,...a] of P.items)I[k](grp(x,z,ry),...a);
// bus
const bus=(P.bus||[]).map(p=>{const c=new T.CatmullRomCurve3(p.map(q=>new T.Vector3(q[0],q[2]??.05,q[1])),false,'catmullrom',.02);add(new T.TubeGeometry(c,p.length*18,.03,8),m.bus,0,0,0,M,0);return c});
const pul=[];const pg=new T.SphereGeometry(.07,12,10);
const send=i=>{const c=bus[i%Math.max(1,bus.length)];if(!c)return;for(let k=0;k<3;k++){const o=new T.Mesh(pg,new T.MeshBasicMaterial({color:'#eafff0'}));M.add(o);pul.push({o,c,t:-k*.09})}};
// tilstedeværelse
const who=(P.who||[]).map(()=>{const g=new T.Group(),a=new T.Mesh(new T.RingGeometry(.24,.32,40),new T.MeshBasicMaterial({color:'#ff9d2e',transparent:true,opacity:.95})),b=new T.Mesh(new T.CircleGeometry(.17,30),a.material),p=new T.Mesh(new T.RingGeometry(.25,.28,40),new T.MeshBasicMaterial({color:'#ff9d2e',transparent:true,opacity:.5}));[a,b,p].forEach(q=>{q.rotation.x=-Math.PI/2;g.add(q)});g.position.y=.05;M.add(g);return{g,p,til:null,on:0,a}});
// lys udefra
const hemi=new T.HemisphereLight('#dfe9f2','#8d8377',1),sun=new T.DirectionalLight('#fff',3);S.add(hemi,sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;const q=Math.max(P.w,P.d)*.72;Object.assign(sun.shadow.camera,{left:-q,right:q,top:q,bottom:-q,near:1,far:70});
const ground=new T.Mesh(new T.PlaneGeometry(200,200),new T.ShadowMaterial({opacity:.22}));ground.rotation.x=-Math.PI/2;ground.position.y=-.33;ground.receiveShadow=true;S.add(ground);
const st={sun:1,az:-.9,el:.8,col:new T.Color('#fff'),sky:1},stT={sun:1,az:-.9,el:.8,col:new T.Color('#fff'),sky:1};
const cam={az:.62,el:.72,r:P.r||30,x:0,y:.3,z:0},camT={...cam};let mx=0,my=0,sx=0;
const place=()=>{const a=cam.az+mx*.07,e=cam.el-my*.04;C.position.set(cam.x+Math.sin(a)*Math.cos(e)*cam.r,cam.y+Math.sin(e)*cam.r,cam.z+Math.cos(a)*Math.cos(e)*cam.r);C.lookAt(cam.x,cam.y,cam.z)};
let W=0,Hh=0;const size=()=>{const w=cv.clientWidth,h=cv.clientHeight;if(!w||!h||(w===W&&h===Hh))return;W=w;Hh=h;R.setPixelRatio(Math.min(devicePixelRatio||1,opt.dpr||1.75));R.setSize(w,h,false);C.aspect=w/h;C.updateProjectionMatrix()};
const step=dt=>{size();const k=1-Math.exp(-dt*3.2),kc=1-Math.exp(-dt*1.9);
 for(const r of rooms){for(const n in r.cur)r.cur[n]+=(r.til[n]-r.cur[n])*(n==='lys'?1-Math.exp(-dt*7):n==='varme'?1-Math.exp(-dt*1.2):1-Math.exp(-dt*2));const v=r.cur.lys;for(const l of r.L){l.bm.color.setRGB(.25+v*1.9,.24+v*1.6,.22+v*1.15);l.gm.opacity=v*.75*(1-.45*st.sky);l.s.intensity=v*(r.styrke||17)}r.hm.opacity=r.cur.varme*.34}
 for(const b of blinds){const v=rooms[b.r].cur.skaerm;b.sl.forEach((s,i)=>{s.position.y=b.top-.02-(i/(b.sl.length-1))*(b.h-.12)*v-(1-v)*i*.004})}
 for(const n of['sun','az','el','sky'])st[n]+=(stT[n]-st[n])*k;st.col.lerp(stT.col,k);
 sun.intensity=st.sun*3.1;sun.color.copy(st.col);sun.position.set(Math.sin(st.az)*Math.cos(st.el)*30,Math.sin(st.el)*30,-Math.cos(st.az)*Math.cos(st.el)*30);hemi.intensity=.62+st.sky*1.75;ground.material.opacity=.2*Math.min(1,st.sun+.15);hemi.color.set('#5f7fae').lerp(new T.Color('#e8eff4'),st.sky);
 for(let i=pul.length-1;i>=0;i--){const p=pul[i];p.t+=dt*.75;p.o.visible=p.t>0&&p.t<1;if(p.t>=1){M.remove(p.o);pul.splice(i,1)}else if(p.t>0)p.c.getPointAt(p.t,p.o.position)}
 who.forEach((w,i)=>{if(w.til){w.g.position.x+=(w.til[0]-w.g.position.x)*(1-Math.exp(-dt*2.2));w.g.position.z+=(w.til[1]-w.g.position.z)*(1-Math.exp(-dt*2.2))}w.on+=((w.til?1:0)-w.on)*k;w.a.material.opacity=w.on*.95;const f=(performance.now()/1600+i*.3)%1;w.p.scale.setScalar(1+f*1.6);w.p.material.opacity=w.on*(1-f)*.6;w.g.visible=w.on>.02});
 for(const n in cam)cam[n]+=(camT[n]-cam[n])*kc;sx+=0;place();R.render(S,C)};
let run=0,last=0,vis=true;const loop=t=>{if(!run)return;const dt=Math.min(.05,(t-last)/1000||.016);last=t;if(vis)step(dt);requestAnimationFrame(loop)};
new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(cv);
addEventListener('pointermove',e=>{if(e.pointerType==='mouse'){mx=e.clientX/innerWidth*2-1;my=e.clientY/innerHeight*2-1}},{passive:true});
const api={rooms,scene:S,model:M,camT,
 set(s){if(s.rum)for(const n in s.rum){const r=rooms.find(q=>q.id===n);if(r)Object.assign(r.til,s.rum[n])}if(s.sol)Object.assign(stT,{...s.sol,col:new T.Color(s.sol.col||'#fff')});if(s.who)s.who.forEach((p,i)=>{const w=who[i];if(!w)return;if(p&&!w.til)w.g.position.set(p[0],.05,p[1]);w.til=p});if(s.bus!=null)[].concat(s.bus).forEach(send)},
 aim(c){Object.assign(camT,c)},snap(){Object.assign(cam,camT);Object.assign(st,{...stT,col:stT.col.clone()});rooms.forEach(r=>Object.assign(r.cur,r.til))},step,
 project(x,y,z){const v=new T.Vector3(x,y,z).project(C);return[(v.x+1)/2*W,(1-v.y)/2*Hh]},
 start(){if(!run){run=1;requestAnimationFrame(loop)}},stop(){run=0}};
size();place();return api}
const PLANER={
kontor:{w:17,d:9.6,r:33,cut:1.25,
 rooms:[{id:'kontor',navn:'Kontor',x:-6.4,z:-2.6,w:4.2,d:4.4,floor:'carpet',lamps:[[-.8,-.3],[.9,-.3]]},{id:'moede',navn:'Mødelokale',x:-1.7,z:-2.6,w:5.2,d:4.4,floor:'carpet',lamps:[[-1.1,0],[1.1,0]]},{id:'aabent',navn:'Åbent kontor',x:4.7,z:-2.6,w:7.6,d:4.4,floor:'carpet',lamps:[[-2.3,-.2],[0,-.2],[2.3,-.2]]},
  {id:'gang',navn:'Gang',x:0,z:.45,w:17,d:1.7,floor:'tile',lamps:[[-5.6,0],[-1.8,0],[1.9,0],[5.6,0]],pendel:0,styrke:9},{id:'kantine',navn:'Kantine',x:-3.6,z:3.05,w:9.8,d:3.5,lamps:[[-3,0],[0,0],[3,0]]},{id:'teknik',navn:'Teknik',x:4.9,z:3.05,w:7.2,d:3.5,floor:'tile',lamps:[[-1.6,0],[1.6,0]],pendel:0}],
 back:[{r:0,at:-6.4,w:3.2,sill:.8,head:2.25},{r:1,at:-1.7,w:3.8,sill:.8,head:2.25},{r:2,at:2.9,w:3,sill:.8,head:2.25},{r:2,at:6.5,w:3,sill:.8,head:2.25}],
 left:[{r:0,at:-2.6,w:2.6,sill:.8,head:2.25},{r:4,at:3.05,w:2.4,sill:.8,head:2.25}],
 walls:[[-4.3,-4.8,-4.3,-.4],[.9,-4.8,.9,-.4],[-8.5,-.4,-7.2,-.4],[-6.2,-.4,-3.1,-.4],[-2.1,-.4,2.4,-.4],[3.6,-.4,8.5,-.4],[-8.5,1.3,-5.2,1.3],[-3.9,1.3,1.3,1.3],[1.3,1.3,1.3,4.8],[1.3,1.3,3.4,1.3],[4.4,1.3,8.5,1.3]],
 items:[['skriv',-7.2,-3.4,0],['skriv',-5.4,-3.4,0],['skab',-6.4,-.95,2,1.8],['spise',-1.7,-2.7,0,5],['plante',.35,-4.2,0],['skriv',2.2,-3.5,0],['skriv',4.1,-3.5,0],['skriv',6,-3.5,0],['skriv',2.2,-1.5,0],['skriv',4.1,-1.5,0],['skriv',6,-1.5,0],['plante',7.9,-4.2,0],['koekken',-5.9,1.75,0,3.6],['spise',-6.2,3.5,0,3],['spise',-3.4,3.2,0,3],['spise',-.7,3.2,0,3],['tavle',3,1.62,0],['tavle',5.3,1.62,0],['skab',7.3,1.72,0,1.8]],
 bus:[[[3,1.5],[3,1.18],[-7.9,1.18],[-7.9,-.2],[-6.4,-.2]],[[3,1.5],[3,1.18],[-2.6,1.18],[-2.6,-.2],[-1.7,-.2]],[[3,1.5],[3,1.18],[2.9,-.2],[4.7,-.2]],[[3,1.5],[3,1.18],[-.4,1.18],[-.4,1.5]]],who:[0,0,0,0,0]},
hus:{w:13,d:8.8,r:28,cut:1.25,
 rooms:[{id:'koekken',navn:'Køkken',x:-4.1,z:-2.1,w:4.8,d:4.6,lamps:[[-.8,.55],[.8,.55]]},{id:'stue',navn:'Stue',x:2.4,z:-2.1,w:8.2,d:4.6,lamps:[[-2.4,.3],[1.6,.3]],styrke:24},{id:'sove',navn:'Soveværelse',x:-4.4,z:2.3,w:4.2,d:4.2,lamps:[[0,0]],styrke:22},{id:'bad',navn:'Bad',x:-1,z:2.3,w:2.6,d:4.2,floor:'tile',lamps:[[0,0]],pendel:0},{id:'kontor',navn:'Kontor',x:2.1,z:2.3,w:3.6,d:4.2,lamps:[[0,0]],styrke:20},{id:'entre',navn:'Entré',x:5.2,z:2.3,w:2.6,d:4.2,floor:'tile',lamps:[[0,0]],pendel:0}],
 back:[{r:0,at:-4.1,w:2.4,sill:1.05,head:2.2},{r:1,at:.2,w:2.8,sill:.35,head:2.25},{r:1,at:4.2,w:3.2,sill:.35,head:2.25}],left:[{r:0,at:-2,w:1.8,sill:.9,head:2.2},{r:2,at:2.3,w:2.2,sill:.8,head:2.2}],
 walls:[[-1.7,-4.4,-1.7,-1.6],[-6.5,.2,-4.9,.2],[-3.9,.2,-1.3,.2],[-.4,.2,1.4,.2],[2.4,.2,4.6,.2],[5.8,.2,6.5,.2],[-2.3,.2,-2.3,4.4],[.3,.2,.3,4.4],[3.9,.2,3.9,4.4]],
 items:[['koekken',-4.2,-4,0,4],['oe',-4.1,-1.75,0,2.2],['spise',.1,-1.9,0,3],['taeppe',4.1,-1.8,0,3.6,2.6],['sofa',4.1,-.75,2,2.6],['sofabord',4.1,-2.1,0],['plante',6,-3.8,0],['plante',-1.3,-3.9,0],['seng',-5.2,2.4,1],['skab',-4.2,4.05,2,2.4],['bad',-1,.7,0],['toilet',-1.9,2.6,1],['brus',-.4,3.7,0],['skriv',2,1,0],['skab',2.1,4.05,2,1.8],['tavle',5.6,4.2,2]],
 bus:[[[5.6,4],[4.1,4],[4.1,.42],[-1.9,.42],[-1.9,0],[-4.1,0]],[[5.6,4],[4.1,4],[4.1,.42],[3.5,0],[2.4,0]],[[5.6,4],[4.1,4],[4.1,.42],[-4.4,.42]],[[5.6,4],[4.1,4],[4.1,.42],[-1,.42]],[[5.6,4],[4.1,4],[4.1,.42],[2.1,.42]]],who:[0]}
};
