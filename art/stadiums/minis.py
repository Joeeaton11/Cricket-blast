import asyncio,os,sys
from playwright.async_api import async_playwright
D='/tmp/claude-0/-home-claude/39706c2c-9664-54ea-86ec-1a7bc6ff976a/scratchpad/'
ISO=r"""(RM)=>{const T=THREE,sc=__G.x('scene');sc.background=new T.Color(0xff00ff);if(sc.fog){sc.fog.near=1e5;sc.fog.far=2e5;}
const v=new T.Vector3(),M=new T.Matrix4(),bb=new T.Box3();let hid=0,kept=0;
const objs=[];sc.traverse(o=>{if((o.isMesh||o.isPoints||o.isSprite||o.isLine)&&o.visible)objs.push(o)});
for(const o of objs){o.updateMatrixWorld();bb.makeEmpty();
 if(o.isInstancedMesh){for(let k=0;k<o.count;k+=Math.max(1,Math.floor(o.count/400))){o.getMatrixAt(k,M);v.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld);bb.expandByPoint(v);}}
 else if(o.isSprite){bb.expandByPoint(v.setFromMatrixPosition(o.matrixWorld));}
 else{const g=o.geometry;if(!g){continue;}if(!g.boundingBox)g.computeBoundingBox();if(!g.boundingBox||!isFinite(g.boundingBox.min.x))continue;bb.copy(g.boundingBox).applyMatrix4(o.matrixWorld);}
 const c=bb.getCenter(new T.Vector3()),s=bb.getSize(new T.Vector3());
 const r=Math.hypot(c.x,c.z),w=Math.max(s.x,s.z);
 if((window.__NOBASE&&s.y<3&&w>200&&c.y<3)||o.isLine||o.isLineSegments||(w>170&&Math.min(s.x,s.z)<40)||r>RM||w>RM*2.05||c.y<-30||c.y>260){o.visible=false;o.layers.set(31);hid++;}else kept++;}
return [hid,kept];}"""
PROP=r"""(RO)=>{const T=THREE,sc=__G.x('scene'),rd=__G.x('renderer');sc.background=new T.Color(0xff00ff);if(sc.fog){sc.fog.near=1e5;sc.fog.far=2e5;}
const RS=RO+38,LP=[];sc.traverse(o=>{if(o.isSpotLight)LP.push(new T.Vector3().setFromMatrixPosition(o.matrixWorld))});
const nearLamp=(x,z)=>LP.some(q=>Math.hypot(q.x-x,q.z-z)<11);
const pl=[];for(let i=0;i<48;i++){const a=i/48*Math.PI*2;pl.push(new T.Plane(new T.Vector3(-Math.cos(a),0,-Math.sin(a)),RO+6));}rd.localClippingEnabled=true;
const bb=new T.Box3(),c=new T.Vector3(),z=new T.Vector3(),v=new T.Vector3(),M=new T.Matrix4(),Z=new T.Matrix4().makeScale(0,0,0);const st={hide:0,clip:0,keep:0,inst:0};
const objs=[];sc.traverse(o=>{if((o.isMesh||o.isPoints||o.isSprite||o.isLine)&&o.visible)objs.push(o)});
const hide=o=>{o.visible=false;o.layers.set(31);st.hide++;};
for(const o of objs){o.updateMatrixWorld();
 if(o.isLine||o.isLineSegments){hide(o);continue;}
 if(o.isSprite){v.setFromMatrixPosition(o.matrixWorld);if(Math.hypot(v.x,v.z)>RS&&!nearLamp(v.x,v.z))hide(o);continue;}
 if(o.isInstancedMesh){let ch=0;for(let k=0;k<o.count;k++){o.getMatrixAt(k,M);v.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld);const r=Math.hypot(v.x,v.z);if(r>RO+4&&!nearLamp(v.x,v.z)&&(r>RS||v.y<25)){o.setMatrixAt(k,Z);ch=1;st.inst++;}}if(ch)o.instanceMatrix.needsUpdate=true;continue;}
 const g=o.geometry;if(!g)continue;if(!g.boundingBox)g.computeBoundingBox();if(!g.boundingBox||!isFinite(g.boundingBox.min.x))continue;
 bb.copy(g.boundingBox).applyMatrix4(o.matrixWorld);bb.getCenter(c);bb.getSize(z);const r=Math.hypot(c.x,c.z),w=Math.max(z.x,z.z);
 if(nearLamp(c.x,c.z)&&w<40){st.keep++;continue;}                         // floodlight towers, whole
 if(z.y<3&&w>170&&bb.max.y<3){hide(o);continue;}                         // flat ground and plazas under the stadium
 if(w>2*RO+30){const P=g.attributes.position,ix=g.index?g.index.array:null,n=ix?ix.length:P.count,keep=[],RR=RO+6;const ctr=new T.Vector3();for(let i=0;i<n;i+=3){ctr.set(0,0,0);for(let q=0;q<3;q++){v.fromBufferAttribute(P,ix?ix[i+q]:i+q).applyMatrix4(o.matrixWorld);ctr.add(v);}ctr.multiplyScalar(1/3);if(Math.hypot(ctr.x,ctr.z)<=RR&&!nearLamp(ctr.x,ctr.z)||nearLamp(ctr.x,ctr.z)&&false)for(let q=0;q<3;q++)keep.push(ix?ix[i+q]:i+q);}if(keep.length===0)hide(o);else{const g2=g.clone();g2.setIndex(keep);o.geometry=g2;}st.clip++;continue;}   // city and terrain built as one big piece: trimmed at the wall
 if(r>RS){hide(o);continue;}                                              // anything out beyond the stadium
 if(r-w/2>RO-2&&bb.max.y<25){hide(o);continue;}                           // low clutter wholly outside the outer wall: houses, trees, signs
 st.keep++;}
return JSON.stringify(st);}"""
PROP2=r"""(RO)=>{const T=THREE,sc=__G.x('scene'),rd=__G.x('renderer');sc.background=new T.Color(0xff00ff);if(sc.fog){sc.fog.near=1e5;sc.fog.far=2e5;}
const LP=[];sc.traverse(o=>{if(o.isSpotLight){const p=new T.Vector3().setFromMatrixPosition(o.matrixWorld);LP.push(new T.Vector2(p.x,p.z));}});while(LP.length<10)LP.push(new T.Vector2(1e5,1e5));
const nearLamp=(x,z)=>LP.some(q=>Math.hypot(q.x-x,q.y-z)<11);
const U={cuInv:{value:new T.Matrix4()},cuVP:{value:new T.Vector2(1,1)},cuR:{value:RO+6},cuG:{value:RO-25},cuT:{value:RO-18},cuL:{value:LP.slice(0,10)}};const UW=Object.assign({},U,{cuR:{value:window.__RW||1e6},cuT:{value:1e6}});window.__CUTU=U;
const DECL="uniform mat4 cuInv;uniform vec2 cuVP;uniform float cuR;uniform float cuG;uniform float cuT;uniform vec2 cuL[10];\n";
const CHK="{vec4 nd=vec4(gl_FragCoord.xy/cuVP*2.-1.,gl_FragCoord.z*2.-1.,1.);vec4 wp=cuInv*nd;wp.xyz/=wp.w;float rr=length(wp.xz);bool lamp=false;for(int i=0;i<10;i++){if(distance(wp.xz,cuL[i])<10.)lamp=true;}if((rr>cuR||(rr>cuG&&wp.y<2.6)||(rr>cuT))&&!lamp)discard;}\n";
const bb=new T.Box3(),c=new T.Vector3(),z=new T.Vector3();const st={hide:0,whole:0,cut:0};const done=new Map();
const objs=[];sc.traverse(o=>{if((o.isMesh||o.isPoints||o.isSprite||o.isLine)&&o.visible)objs.push(o)});
const hide=o=>{o.visible=false;o.layers.set(31);st.hide++;};
const cutMat=(m,W)=>{if(done.has(m))return done.get(m);const q=m,UU=W?UW:U;const pb=q.onBeforeCompile,pk=q.customProgramCacheKey;q.onBeforeCompile=function(sh,r){if(pb)pb.call(this,sh,r);sh.uniforms.cuInv=U.cuInv;sh.uniforms.cuVP=U.cuVP;sh.uniforms.cuR=UU.cuR;sh.uniforms.cuG=U.cuG;sh.uniforms.cuT=UU.cuT;sh.uniforms.cuL=U.cuL;sh.fragmentShader=sh.fragmentShader.replace(/void\s+main\s*\(\s*\)\s*\{/,x=>DECL+x+CHK);};q.customProgramCacheKey=function(){return (pk?pk.call(this):'')+(W?'|cutw':'|cut');};q.needsUpdate=true;done.set(m,q);return q;};
const keepWhole=[];
for(const o of objs){o.updateMatrixWorld();
 if(o.isLine||o.isLineSegments){hide(o);continue;}
 let cx=0,cz=0,w=0,flat=false;
 if(o.isSprite){const p=new T.Vector3().setFromMatrixPosition(o.matrixWorld);cx=p.x;cz=p.z;if(p.y<20&&Math.hypot(p.x,p.z)>RO-28){hide(o);continue;}}
 else if(o.isInstancedMesh){w=1e9;const hs={};let grey=true;if(o.material&&o.material.color){o.material.color.getHSL(hs);grey=hs.s<.15;}const M=new T.Matrix4(),p=new T.Vector3(),Z=new T.Matrix4().makeScale(0,0,0);let ch=0,out=0;for(let k=0;k<o.count;k++){o.getMatrixAt(k,M);p.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld);const rr=Math.hypot(p.x,p.z);if(rr>RO-18)out++;if(rr>RO-(window.__INSTPAD||18)&&p.y<(grey?12:30)&&!(grey&&nearLamp(p.x,p.z))){o.setMatrixAt(k,Z);ch=1;}}if(ch)o.instanceMatrix.needsUpdate=true;if(!grey&&out>o.count*.6){hide(o);continue;}}
 else{const g=o.geometry;if(g){if(!g.boundingBox)g.computeBoundingBox();if(g.boundingBox&&isFinite(g.boundingBox.min.x)){bb.copy(g.boundingBox).applyMatrix4(o.matrixWorld);bb.getCenter(c);bb.getSize(z);cx=c.x;cz=c.z;w=Math.max(z.x,z.z);flat=z.y<3&&w>170&&bb.max.y<3;}else w=1e9;}}
 if(flat||(w>2*RO+80&&w<1e8)){hide(o);continue;}
 const r=Math.hypot(cx,cz);
 {const m0=Array.isArray(o.material)?o.material[0]:o.material;if(o.isSprite||o.isInstancedMesh||!o.geometry){}else if(m0&&m0.color&&!o.isInstancedMesh&&!o.isSprite&&bb.max.y<25){const hsl={};m0.color.getHSL(hsl);if((r>RO-28&&hsl.h>.17&&hsl.h<.47&&hsl.s>.15)||(r>RO-12&&hsl.h>.05&&hsl.h<.47&&hsl.s>.3)||(hsl.h>.17&&hsl.h<.47&&hsl.s>.12&&bb.max.y<14&&z.y>2&&w>150)){hide(o);continue;}}}   // trees and bushes round the outside
 if(!o.isInstancedMesh&&!o.isSprite&&o.geometry&&bb.max.y<9&&w<40&&!nearLamp(cx,cz)){const P=o.geometry.attributes.position;let mn=1e9;const vv=new T.Vector3();for(let i=0;i<P.count;i+=Math.max(1,P.count>>8)){vv.fromBufferAttribute(P,i).applyMatrix4(o.matrixWorld);mn=Math.min(mn,Math.hypot(vv.x,vv.z));}if(mn>RO-30){hide(o);continue;}}   // ground-level bits out on the concourse
 let greyish=true;{const m0=Array.isArray(o.material)?o.material[0]:o.material;if(m0&&m0.color){const h2={};m0.color.getHSL(h2);greyish=h2.s<.2;}}
 if((r<RO-4&&w<2*RO+40)||(nearLamp(cx,cz)&&w<40&&(o.isSprite||greyish||bb.max.y>20))){keepWhole.push(o);st.whole++;continue;}
 st.cut++;}
// a piece kept whole gets its own copy of any material it shares with a piece being cut
const cutSet=new Set();for(const o of objs){if(!o.visible||keepWhole.includes(o))continue;(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>m&&cutSet.add(m));}
for(const o of keepWhole){const fix=m=>{if(!m||!cutSet.has(m))return m;const q=m.clone();q.onBeforeCompile=m.onBeforeCompile;if(m.customProgramCacheKey!==T.Material.prototype.customProgramCacheKey)q.customProgramCacheKey=m.customProgramCacheKey;if(m.uniforms)q.uniforms=m.uniforms;return q;};o.material=Array.isArray(o.material)?o.material.map(fix):fix(o.material);}
cutSet.forEach(m=>cutMat(m,false));keepWhole.forEach(o=>(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>{if(m&&!cutSet.has(m))cutMat(m,true)}));
window.__CUTUPD=()=>{const cam=window.__LOOK.camera;cam.updateMatrixWorld();U.cuInv.value.copy(cam.matrixWorld).multiply(cam.projectionMatrixInverse);const v=new T.Vector2();rd.getDrawingBufferSize(v);U.cuVP.value.copy(v);};setInterval(window.__CUTUPD,50);
st.low=(()=>{const a=[];objs.forEach(o=>{if(!o.visible)return;if(o.isInstancedMesh){const M=new T.Matrix4(),p=new T.Vector3();let n=0;for(let k=0;k<o.count;k++){o.getMatrixAt(k,M);if(M.elements[0]===0&&M.elements[5]===0)continue;p.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld);if(Math.hypot(p.x-56,p.z-106)<9)n++;}if(n)a.push(['I',o.count,n,o.material.type,o.material.color&&o.material.color.getHexString(),!!o.material.map,!!o.geometry.attributes.color]);return;}if(o.isSprite){const p=new T.Vector3().setFromMatrixPosition(o.matrixWorld);if(Math.hypot(p.x-56,p.z-106)<9)a.push(['S',[p.x,p.y,p.z].map(Math.round)]);return;}if(!o.geometry||!o.geometry.boundingBox)return;bb.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld);bb.getCenter(c);if(Math.hypot(c.x-56,c.z-106)<9)a.push([o.type,o.material.type,o.material.color&&o.material.color.getHexString(),[c.x,c.y,c.z].map(Math.round),keepWhole.includes(o)])});return a})();st.scr=(()=>{const out=[];objs.forEach(o=>{if(!o.visible||o.layers.mask!==1&&o.layers.mask!==undefined&&!o.layers.test(new T.Layers()))return;if(o.isSprite){const p=new T.Vector3().setFromMatrixPosition(o.matrixWorld);if(p.z>100&&Math.abs(p.x)<45)out.push(['S',[p.x,p.y,p.z].map(Math.round)]);return;}if(o.isInstancedMesh){const M=new T.Matrix4(),p=new T.Vector3();let n=0;for(let k=0;k<o.count;k++){o.getMatrixAt(k,M);p.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld);if(p.z>100&&Math.abs(p.x)<45&&p.y<15&&M.elements[0]!==0)n++;}if(n)out.push(['I',o.material.type,n,o.count,keepWhole.includes(o)]);return;}const g=o.geometry;if(!g||!g.boundingBox)return;bb.copy(g.boundingBox).applyMatrix4(o.matrixWorld);bb.getCenter(c);bb.getSize(z);if(c.z>100&&Math.abs(c.x)<45&&c.y<15)out.push([o.type,o.material.type,keepWhole.includes(o)?'W':'C',[c.x,c.y,c.z,z.x,z.y,z.z].map(Math.round)])});return out.slice(0,25)})();st.big=keepWhole.filter(o=>{if(o.isInstancedMesh||o.isSprite||!o.geometry)return false;bb.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld);bb.getSize(z);bb.getCenter(c);return z.x>25&&z.y>8&&z.z>8&&Math.hypot(c.x,c.z)>60}).map(o=>{bb.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld);bb.getSize(z);bb.getCenter(c);return [o.type,o.material&&o.material.type,[c.x,c.y,c.z,z.x,z.y,z.z].map(a=>Math.round(a))]}).slice(0,15);
return JSON.stringify(st);}"""
WALL=r"""(cfg)=>{const T=THREE,sc=__G.x('scene');const RO=cfg.ro;const LP=[];sc.traverse(o=>{if(o.isSpotLight){const p=new T.Vector3().setFromMatrixPosition(o.matrixWorld);LP.push(p)}});
const nearLamp=(x,z)=>LP.some(q=>Math.hypot(q.x-x,q.z-z)<12);
const N=144,rs=[...Array(N)].map(()=>[]),v=new T.Vector3();
sc.traverse(o=>{if(!o.isMesh||!o.visible||o.isInstancedMesh||!o.geometry)return;let p=o;while(p){if(!p.visible)return;p=p.parent;}const P=o.geometry.attributes.position;if(!P)return;o.updateMatrixWorld();const st=Math.max(1,Math.floor(P.count/6000));
 for(let i=0;i<P.count;i+=st){v.fromBufferAttribute(P,i).applyMatrix4(o.matrixWorld);const r=Math.hypot(v.x,v.z);if(r<60||r>RO+40||v.y<1.5||v.y>70||nearLamp(v.x,v.z))continue;let a=Math.atan2(v.z,v.x);if(a<0)a+=Math.PI*2;rs[Math.floor(a/(Math.PI*2)*N)%N].push([r,v.y]);}});
// the wall line: how far out the stands' solid back reaches at each angle, and how high it stands there
let R=rs.map(b=>{if(b.length<8)return null;const rr=b.map(q=>q[0]).sort((a,b)=>a-b);return rr[Math.floor(rr.length*cfg.pct)];});
for(let k=0;k<3;k++)R=R.map((x,i)=>x==null?(R[(i+N-1)%N]||R[(i+1)%N]):x);
const med=(a,i,w)=>{const q=[];for(let j=-w;j<=w;j++){const x=a[(i+j+N)%N];if(x!=null)q.push(x);}q.sort((a,b)=>a-b);return q[q.length>>1];};
R=R.map(x=>x==null?x:Math.min(x,cfg.rcap||1e9));R=R.map((x,i)=>med(R,i,4));R=R.map((x,i)=>(R[(i+N-1)%N]+2*x+R[(i+1)%N])/4);
let Hh=rs.map((b,i)=>{const r0=R[i];let h=0;b.forEach(q=>{if(q[0]>r0-7&&q[0]<r0+3&&q[1]>h)h=q[1]});return h;});
Hh=Hh.map((x,i)=>med(Hh,i,5));Hh=Hh.map(h=>Math.max(cfg.hmin,Math.min(h*cfg.hf,cfg.hmax)));
// facade texture
const cv=document.createElement('canvas');cv.width=512;cv.height=256;const g=cv.getContext('2d');
const R_=(c,x,y,w,h)=>{g.fillStyle=c;g.fillRect(x,y,w,h);};const st=cfg.style||'grid';
R_(cfg.c1,0,0,512,256);
if(st==='wankhede'){ // cream concrete frame with a grid of deep openings
 R_('#9aa0a8',0,0,512,14);for(let r=0;r<5;r++)for(let c=0;c<8;c++){R_('#4b4a4f',c*64+8,22+r*46,48,32);R_('#7a776e',c*64+8,22+r*46,48,4);}for(let c=0;c<=8;c++)R_('#f1e6bd',c*64-4,14,8,242);}
else if(st==='delhi'){ // sandstone blocks, tall red panels and blue window columns
 for(let y=0;y<256;y+=32)R_('#d6c49e',0,y,512,3);for(let c=0;c<4;c++){const x=c*128;R_('#c3302b',x+14,10,30,236);R_('#2d4fb5',x+64,10,40,236);for(let y=16;y<246;y+=20)R_('#1d2740',x+70,y,28,12);}}
else if(st==='chepauk'){ // white with long ribbon windows
 for(const y of [40,104,168]){R_('#4b5b70',0,y,512,30);R_('#8fa1b5',0,y,512,5);for(let x=0;x<512;x+=32)R_('#e9ecef',x,y,3,30);}R_('#dfe1e3',0,236,512,20);}
else if(st==='cubbon'){ // off-white floors, window rows, red and blue lines
 R_('#c0302a',0,8,512,10);R_('#2b3f8f',0,22,512,4);for(const y of [44,100,156,208]){for(let x=6;x<512;x+=32)R_('#4a4f5c',x,y,22,24);R_('#d9d5cc',0,y+28,512,4);}}
else if(st==='eden'){ // pale wall behind white V struts
 R_('#9a9c9e',0,40,512,170);for(let x=6;x<512;x+=24)for(const y of [60,110,160])R_('#5a5c60',x,y,16,22);g.strokeStyle='#ffffff';g.lineWidth=11;g.beginPath();for(let x=0;x<=512;x+=128){g.moveTo(x,30);g.lineTo(x+64,226);g.lineTo(x+128,30);}g.stroke();R_('#f4f4f2',0,20,512,14);R_('#f4f4f2',0,222,512,34);}
else if(st==='uppal'){ // sand-coloured floors, window grid, red band under the roof
 R_('#c8302a',0,0,512,26);for(let r=0;r<4;r++){R_('#c2b08a',0,40+r*54,512,4);for(let x=8;x<512;x+=28)R_('#4f4a44',x,50+r*54,18,30);}}
else if(st==='jaipur'){ // red-brown stepped sandstone with an ochre band of arches
 for(let y=0;y<256;y+=42){R_('#8c3b2a',0,y,512,6);}R_('#d4a24c',0,96,512,64);for(let x=8;x<512;x+=40){g.fillStyle='#a8402e';g.beginPath();g.moveTo(x,160);g.lineTo(x,118);g.arc(x+12,118,12,Math.PI,0);g.lineTo(x+24,160);g.fill();}}
else if(st==='ahmedabad'){ // white grid behind the steel
 for(let r=0;r<5;r++){R_('#d8dade',0,20+r*46,512,3);for(let x=6;x<512;x+=22)R_('#7c8492',x,28+r*46,14,26);}}
else if(st==='hpca'){ // coral walls, white-framed windows, cream cornice
 R_('#f0e4cc',0,0,512,16);R_('#f0e4cc',0,124,512,8);for(const y of [34,150]){for(let x=10;x<512;x+=42){R_('#ffffff',x,y,28,56);R_('#5a3a3a',x+4,y+4,20,48);R_('#ffffff',x+12,y+4,4,48);}}}
else if(st==='ekana'){ // pale grey concrete: pointed arches at the foot, a band of round windows, a lattice frieze
 R_('#b9bcbf',0,0,512,10);for(let x=0;x<512;x+=16)R_('#c6c8ca',x,58,8,4);for(let x=10;x<512;x+=40){g.fillStyle='#55585e';g.beginPath();g.arc(x+10,40,6,0,Math.PI*2);g.fill();}
 for(let x=0;x<512;x+=32){g.fillStyle='#3a3d44';g.beginPath();g.moveTo(x+5,250);g.lineTo(x+5,170);g.quadraticCurveTo(x+6,140,x+16,124);g.quadraticCurveTo(x+26,140,x+27,170);g.lineTo(x+27,250);g.fill();R_('#e2e3e4',x+29,128,3,122);}}
else{R_(cfg.c2,0,0,512,18);R_(cfg.c2,0,238,512,18);for(let x=0;x<512;x+=64)R_(cfg.c3,x,18,10,220);for(let x=0;x<512;x+=64)for(const y of [44,108,172])R_(cfg.win,x+18,y,38,30);}
const tex=new T.CanvasTexture(cv);tex.wrapS=T.RepeatWrapping;tex.anisotropy=4;
const pos=[],uv=[],idx=[];let L=0;const ins=cfg.inset;
for(let i=0;i<=N;i++){const a=(i%N+.5)/N*Math.PI*2,r=R[i%N]-ins,h=Hh[i%N];const x=Math.cos(a)*r,z=Math.sin(a)*r;if(i>0){const pa=((i-1)%N+.5)/N*Math.PI*2,pr=R[(i-1)%N]-ins;L+=Math.hypot(x-Math.cos(pa)*pr,z-Math.sin(pa)*pr);}
 pos.push(x,0,z,x,h,z);uv.push(L/cfg.tile,0,L/cfg.tile,h/cfg.th);if(i<N){const b=i*2;idx.push(b,b+2,b+1,b+1,b+2,b+3);}}
const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));geo.setIndex(idx);geo.computeVertexNormals();
tex.encoding=T.sRGBEncoding;const wm=new T.MeshBasicMaterial({map:tex,side:T.DoubleSide,color:new T.Color(cfg.tint||0xdedede)});const wall=new T.Mesh(geo,wm);sc.add(wall);
// a slim plinth step round the foot
const pp=[],pi=[];for(let i=0;i<=N;i++){const a=(i%N+.5)/N*Math.PI*2,r0=R[i%N]-ins-.2,r1=R[i%N]-ins+cfg.step;for(const [r,y] of [[r0,1.2],[r1,1.2],[r1,0]])pp.push(Math.cos(a)*r,y,Math.sin(a)*r);if(i<N){const b=i*3;pi.push(b,b+3,b+1,b+1,b+3,b+4,b+1,b+4,b+2,b+2,b+4,b+5);}}
const pg=new T.BufferGeometry();pg.setAttribute('position',new T.Float32BufferAttribute(pp,3));pg.setIndex(pi);pg.computeVertexNormals();sc.add(new T.Mesh(pg,new T.MeshLambertMaterial({color:cfg.plinth,side:T.DoubleSide})));
if(cfg.towers){const tc=document.createElement('canvas');tc.width=256;tc.height=256;const q=tc.getContext('2d');q.fillStyle='#4a4d54';q.fillRect(0,0,256,256);
 for(let k=0;k<5;k++){const y=k*51;q.fillStyle='#e4e5e6';q.fillRect(0,y+22,256,29);q.fillStyle='#c9cbcd';for(let x=0;x<256;x+=16)q.fillRect(x,y+30,8,10);}   // ramp parapets with a gap between each turn
 const tt=new T.CanvasTexture(tc);tt.encoding=T.sRGBEncoding;tt.wrapS=T.RepeatWrapping;tt.repeat.set(3,1);
 const tm=new T.MeshBasicMaterial({map:tt,color:0xdedede}),cap=new T.MeshBasicMaterial({color:0xc8cacc}),core=new T.MeshBasicMaterial({color:0xd4d6d8});
 for(const a of cfg.towers){let aa=a;if(aa<0)aa+=Math.PI*2;const bi=Math.floor(aa/(Math.PI*2)*N)%N,rr=R[bi]-cfg.inset+cfg.tr*.75,h=Hh[bi]*cfg.th2;
  const grp=new T.Group();grp.position.set(Math.cos(a)*rr,0,Math.sin(a)*rr);
  const c1=new T.Mesh(new T.CylinderGeometry(cfg.tr,cfg.tr,h,28,1,true),tm);c1.position.y=h/2;grp.add(c1);
  const c2=new T.Mesh(new T.CylinderGeometry(cfg.tr*.45,cfg.tr*.45,h+2.5,16),core);c2.position.y=(h+2.5)/2;grp.add(c2);   // the stair core rising above
  const tp=new T.Mesh(new T.CylinderGeometry(cfg.tr,cfg.tr,.6,28),cap);tp.position.y=h;grp.add(tp);
  sc.add(grp);}}
return JSON.stringify({rmin:Math.min(...R).toFixed(0),rmax:Math.max(...R).toFixed(0),hmin:Math.min(...Hh).toFixed(0),hmax:Math.max(...Hh).toFixed(0)});}"""
async def main(g,out,RM):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);E=[]
        pg=await b.new_page(viewport={'width':900,'height':900},device_scale_factor=1)
        pg.on('pageerror',lambda e:E.append(str(e)[:300]))
        async def rt(route):
            u=route.request.url.split('three@0.128.0/')[1];await route.fulfill(path=D+'three/package/'+u)
        await pg.route('https://cdn.jsdelivr.net/npm/three@0.128.0/**',rt)
        await pg.goto('http://localhost:8803/index.html#'+g,timeout=120000)
        for i in range(150):
            await asyncio.sleep(1)
            if await pg.evaluate("window.__G&&__G.ready&&__G.ST.mode!=='load'"): break
        await asyncio.sleep(2)
        if os.environ.get('DAY'):await pg.evaluate("__G.x(\"setEvening(false)\")")
        await pg.click('#lk-go'); await asyncio.sleep(2)
        print(g,await pg.evaluate("(()=>{try{return JSON.stringify([__G.x('typeof RX!==\"undefined\"?[RX,RZ]:null')])}catch(e){return ''+e}})()"))
        if os.environ.get('NOBASE'):await pg.evaluate("window.__NOBASE=1")
        RC=os.environ.get('RC')
        if RC:print('clip',await pg.evaluate("(()=>{const T=THREE,r=__G.x('renderer'),R=%s,pl=[];for(let i=0;i<32;i++){const a=i/32*Math.PI*2;pl.push(new T.Plane(new T.Vector3(-Math.cos(a),0,-Math.sin(a)),R));}r.localClippingEnabled=true;const bb=new T.Box3(),c=new T.Vector3(),z=new T.Vector3(),tw=new Set(),all=[],LP=[];__G.x('scene').traverse(o=>{if(o.isSpotLight)LP.push(new T.Vector3().setFromMatrixPosition(o.matrixWorld))});__G.x('scene').traverse(o=>{if(!o.isMesh||!o.material)return;all.push(o);if(o.isInstancedMesh){o.updateMatrixWorld();const M=new T.Matrix4(),v=new T.Vector3(),cc=new T.Vector3();let sp=0;for(let k=0;k<o.count;k++){o.getMatrixAt(k,M);v.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld);cc.add(v);}cc.multiplyScalar(1/Math.max(1,o.count));for(let k=0;k<o.count;k++){o.getMatrixAt(k,M);v.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld);sp=Math.max(sp,Math.hypot(v.x-cc.x,v.z-cc.z));}if(sp<12&&LP.some(q=>Math.hypot(q.x-cc.x,q.z-cc.z)<11))tw.add(o);return;}if(!o.geometry)return;const g=o.geometry;if(!g.boundingBox)g.computeBoundingBox();if(!g.boundingBox||!isFinite(g.boundingBox.min.x))return;o.updateMatrixWorld();bb.copy(g.boundingBox).applyMatrix4(o.matrixWorld);bb.getCenter(c);bb.getSize(z);if(Math.max(z.x,z.z)<40&&LP.some(q=>Math.hypot(q.x-c.x,q.z-c.z)<11))tw.add(o);});tw.forEach(o=>{o.material=Array.isArray(o.material)?o.material.map(m=>{const q=m.clone();q.clippingPlanes=null;return q}):(()=>{const q=o.material.clone();q.onBeforeCompile=o.material.onBeforeCompile;q.customProgramCacheKey=o.material.customProgramCacheKey;q.clippingPlanes=null;return q})();});all.forEach(o=>{if(tw.has(o))return;(Array.isArray(o.material)?o.material:[o.material]).forEach(m=>{m.clippingPlanes=pl;m.clipping=true;m.needsUpdate=true;});});return tw.size})()"%RC))
        if os.environ.get('SPR'):await pg.evaluate("window.__SPR=1")
        if os.environ.get('RW'):await pg.evaluate("window.__RW=%s"%os.environ['RW'])
        if os.environ.get('IP'):await pg.evaluate("window.__INSTPAD=%s"%os.environ['IP'])
        if os.environ.get('RO2'):print(await pg.evaluate(f"(({PROP2}))({os.environ['RO2']})"))
        if os.environ.get('WALL'):print('wall',await pg.evaluate(f"(({WALL}))({os.environ['WALL']})"))
        elif os.environ.get('RO'):print(await pg.evaluate(f"(({PROP}))({os.environ['RO']})"))
        else:print(await pg.evaluate(f"(({ISO}))({RM})"))
        await pg.evaluate("(()=>{const c=document.querySelector('#stage canvas');document.querySelectorAll('body *').forEach(e=>e.style.visibility='hidden');let p=c;while(p){p.style&&(p.style.visibility='visible');p=p.parentElement;}})()")
        x,y,z=eval(os.environ.get('CAM','(0,300,360)'))
        await pg.evaluate(f"(()=>{{const L=window.__LOOK;L.controls.target.set(0,-10,0);L.camera.position.set({x},{y},{z});L.controls.update();}})()"); await asyncio.sleep(2)
        RB=float(os.environ.get('RB','128'))
        js="(()=>{const T=THREE,L=window.__LOOK,cam=L.camera,cv=document.querySelector('#stage canvas'),W=cv.clientWidth,H=cv.clientHeight;cam.updateMatrixWorld();const P=v=>{v.project(cam);return [(v.x+1)/2*W,(1-v.y)/2*H]};const pts=[];for(const y of [0,40%s])for(let i=0;i<72;i++){const a=i/72*Math.PI*2;pts.push(P(new T.Vector3(Math.cos(a)*%f,y,Math.sin(a)*%f)));}const sp=[];__G.x('scene').traverse(o=>{if(o.isSpotLight||(window.__SPR&&o.isSprite&&o.visible)){const v=new T.Vector3().setFromMatrixPosition(o.matrixWorld);if(Math.hypot(v.x,v.z)<%f)sp.push(P(v));}});const tw=[],bb=new T.Box3(),c=new T.Vector3(),z=new T.Vector3();__G.x('scene').traverse(o=>{if(!(o.isMesh)||!o.visible||!o.geometry||o.isInstancedMesh)return;let p=o;while(p){if(!p.visible)return;p=p.parent;}const g=o.geometry;if(!g.boundingBox)g.computeBoundingBox();if(!g.boundingBox||!isFinite(g.boundingBox.min.x))return;bb.copy(g.boundingBox).applyMatrix4(o.matrixWorld);bb.getCenter(c);bb.getSize(z);if(Math.hypot(c.x,c.z)>%f||Math.max(z.x,z.z)>34||bb.max.y<38)return;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const X of [bb.min.x,bb.max.x])for(const Y of [bb.min.y,bb.max.y])for(const Z of [bb.min.z,bb.max.z]){const q=P(new T.Vector3(X,Y,Z));x0=Math.min(x0,q[0]);y0=Math.min(y0,q[1]);x1=Math.max(x1,q[0]);y1=Math.max(y1,q[1]);}tw.push([x0,y0,x1,y1]);});return JSON.stringify({pts,sp,tw,W,H});})()"%(os.environ.get('XY',''),RB,RB,RB,RB+40)
        open(out+'_m.json','w').write(await pg.evaluate(js))
        await pg.evaluate("__G.x('scene').background=new THREE.Color(0x000000)");await asyncio.sleep(.6);await pg.screenshot(path=out+'_b.png')
        await pg.evaluate("__G.x('scene').background=new THREE.Color(0xffffff)");await asyncio.sleep(.6);await pg.screenshot(path=out+'_w.png')
        print('errors',E[:3]);await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 170))
