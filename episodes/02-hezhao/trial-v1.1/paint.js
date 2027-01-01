// One drawing space for print, camera back and projector. Coordinates are at 720p.
import {seeded} from '/particles.mjs';
const W=1280,H=720,pi=Math.PI,{sin,cos,exp,pow,sqrt}=Math;
const mix=(a,b,t)=>a+t*(b-a), sat=t=>Math.max(0,Math.min(t,1));
function ease(a,b,f){const k=sat((f-a)/(b-a));return k*k*(3-2*k)}
let c;
const rgb=(r,g,b,a=1)=>'rgba('+r+','+g+','+b+','+a+')';
const ink='#11162a', ivory='#fff6dc', cyan='#66e7ff', gold='#ffae61';
function layer(w,h,fn){
  let canvas=document.createElement('canvas');canvas.width=w;canvas.height=h;
  const old=c;c=canvas.getContext('2d',{willReadFrequently:true});fn();c=old;return canvas;
}
function group(fn){c.save();fn();c.restore()}
function local(x,y,r,s,fn){group(()=>{c.translate(x,y);c.rotate(r);c.scale(s,s);fn()})}
function alpha(a,fn){if(a>.0001)group(()=>{c.globalAlpha*=a;fn()})}
function add(fn){group(()=>{c.globalCompositeOperation='lighter';fn()})}
function gradient(g,colors){
  colors.forEach((col,i)=>Array.isArray(col)?g.addColorStop(...col):g.addColorStop(i/(colors.length-1),col));return g;
}
const grad=(y,h,...cols)=>gradient(c.createLinearGradient(0,y,0,y+h),cols);
const across=(x,w,...cols)=>gradient(c.createLinearGradient(x,0,x+w,0),cols);
function rect(x,y,w,h,col,r=0){
  c.fillStyle=col;if(!r)c.fillRect(x,y,w,h);
  else{c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
}
function clip(x,y,w,h,r=0){c.beginPath();c.roundRect(x,y,w,h,r);c.clip()}
function oval(x,y,a,b,col,r=0){
  c.beginPath();c.ellipse(x,y,a,b,r,0,2*pi);c.fillStyle=col;c.fill()
}
function dot(x,y,r,col){oval(x,y,r,r,col)}
function path(pts,col,w=0){
  c.beginPath();c.moveTo(pts[0],pts[1]);
  for(let i=2;i<pts.length;i+=2)c.lineTo(pts[i],pts[i+1]);
  if(w){c.lineWidth=w;c.strokeStyle=col;c.stroke()}else{c.closePath();c.fillStyle=col;c.fill()}
}
const line=(x,y,X,Y,col,w=1)=>path([x,y,X,Y],col,w);
function glow(x,y,r,col,amount=1,ratio=1){
  local(x,y,0,1,()=>{
    c.scale(1,ratio);c.globalAlpha*=amount;
    rect(-r,-r,2*r,2*r,gradient(c.createRadialGradient(0,0,0,0,0,r),
      [col,[.16,col+'a8'],[.44,col+'47'],col+'00']))
  })
}
function shadow(blur,x,y,col,fn){group(()=>{
  c.shadowColor=col;c.shadowBlur=blur;c.shadowOffsetX=x;c.shadowOffsetY=y;fn()
})}
function label(t,x,y,size,col,font='Microsoft YaHei',weight=600){
  c.font=weight+' '+size+'px "'+font+'",sans-serif';c.textAlign='center';
  c.textBaseline='middle';c.fillStyle=col;c.fillText(t,x,y)
}
function grain(w,h,amt,r){
  const im=c.getImageData(0,0,w,h),p=im.data;
  for(let i=0;i<p.length;i+=4){
    const d=(r()+r()-1)*amt;p[i]+=d;p[i+1]+=d;p[i+2]+=d;
  }
  c.putImageData(im,0,0)
}
function spark(x,y,r,col){
  glow(x,y,r*2,col,.52);dot(x,y,.17*r,ivory);
  for(let a of [0,pi/2])local(x,y,a,r,()=>path([-1,0,0,-.07,1,0,0,.07],col))
}
function shade(){
  rect(0,0,W,H,gradient(c.createRadialGradient(640,315,200,640,315,790),
    ['#00051800',[.65,'#0004151d'],'#00041497']))
}
// Original evening school field, painted once. Never bake exposure trails into this plate.
function school(){
  const r=seeded(781), w=1440,h=900;
  rect(0,0,w,h,grad(0,255,'#0c1c43','#354679','#956383','#f69274'));
  for(let i=0;i<190;i++)dot(w*r(),r()*140,r()*1.35,'#fff7e899');
  for(let k=0;k<24;k++){
    const x=r()*w,y=48+r()*140;
    for(let j=0;j<35;j++)oval(x+r()*380,y+r()*14,40*r()+2,5*r()+.4,'#ffacab0c',-.04)
  }
  glow(985,190,440,'#ff9675',.58,.5);
  for(let x=0;x<w;){
    const y=120+r()*110,dx=26+r()*60;
    rect(x,y,dx,300,'#413b5b99');
    for(let i=x+3;i<x+dx-6;i+=8)for(let j=y+8;j<260;j+=11)
      if(r()<.25)rect(i,j,3,4,'#ffcb8957');
    x+=dx
  }
  function block(x,y,n,levels){
    const col='#172038',width=n*41+6;
    rect(x,y,width,260,grad(y,155,'#232844','#121932'));
    rect(x-6,y-2,width+12,6,col);rect(x-5,y-4,width+11,1,'#ef947e');
    for(let j=0;j<levels;j++)for(let i=0;i<n;i++){
      const u=x+i*41+7,v=y+j*36+10,on=r()<.4;
      rect(u,v,30,20,on?grad(v,20,'#ffc081','#ac6766'):'#3b4564');
      for(let k=1;k<=3;k++)rect(u+k*7,v,1.5,20,col);
      rect(u,v+6,30,2,col);rect(u-2,v+21,34,2,'#0f1929');
      if(on)glow(u+15,v+10,40,'#ff9656',.25)
    }
    rect(x+width,y+7,8,185,col)
  }
  block(0,96,9,5);block(350,146,5,3);block(1070,163,4,3);block(1232,113,6,4);
  rect(205,65,76,204,'#192037');rect(199,60,88,8,'#101931');
  dot(243,102,25,'#725767');dot(243,102,21,'#fbd598');line(243,102,233,99,ink,3);
  line(243,102,247,84,ink,2);glow(243,102,65,'#ffb667',.32);
  for(let x=0;x<w;x+=14){
    const y=245-58*r()-26*sin(x*.035);
    for(let j=0;j<60;j++)dot(x+r()*62,y+r()*80,r()*16+1,'#0b192c');
  }
  rect(0,255,w,650,grad(255,645,'#101c2e','#163147','#28213a','#221831','#21182a'));
  rect(0,268,w,6,'#546176');
  for(let x=0;x<w;x+=53)rect(x,252,3,38,'#506076');
  for(let x of [100,580,1000,1350]){
    const a=x<800?-18:18;
    line(x,279,x+a,82,'#162438',6);
    local(x+a,82,-.06,1,()=>{
      rect(-33,-15,66,37,'#202939',3);
      for(let u=-23;u<=23;u+=15)for(let y of [-6,9])dot(u,y,5,'#fffbe2')
    });
    add(()=>{glow(x+a,82,125,'#8ad7ff',.8);glow(x+a,82,160,'#cbf6ff',.46,.09);
      glow(x,290,180,'#8ac5ee',.35,.22)})
  }
  for(let x=22;x<1440;x+=86){dot(x,267,2,'#ffd991');glow(x,267,26,'#ffac6a',.58)}
  // Painted lanes with a chipped start line; recede towards the rail.
  path([0,380,1440,380,1440,900,0,900],grad(380,520,'#542a42','#43253b','#28192c'));
  for(let y of [380,407,444,499,579,701,878]){
    rect(0,y,w,1.8+(y-380)*.008,'#ddd2be62');
    rect(0,y+6,w,1.4,'#080c2255')
  }
  for(let i=0;i<4800;i++)rect(r()*w,340+r()*560,3+r()*27,1,'#f3e2bb0d');
  path([713,379,727,379,758,900,682,900],'#efe3ceaa');
  // Same crescent on both sides of the exposure comparison.
  oval(720,509,19,25,'#f5e8cb');oval(729,500,17,23,'#43253b');
  for(let i=-2;i<=2;i++)if(i){
    path([720+i*240,486,745+i*240,486,733+i*240,499],'#ded5b88f')
  }
  for(let x of [260,1140])glow(x,328,328,'#476c9b',.22,.4);
  rect(0,0,w,h,grad(300,600,'#02091c29','#040c2040','#08091cb4'));
  grain(w,h,15,r)
}
