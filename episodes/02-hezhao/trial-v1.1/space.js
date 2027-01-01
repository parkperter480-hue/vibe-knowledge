// XYZ = (photo x, photo y, elapsed exposure in seconds * .05).
// Orthographic projection keeps timing, glow texture and vector annotation on one matrix.
function tracks(T,field){
  const lens=new T.OrthographicCamera(-1,1,1,-1,.01,20);
  const p=new T.Vector3(), origin=new T.Vector3();
  function camera(tilt,swivel=0){
    lens.position.set(0,-4*sin(tilt),4*cos(tilt));lens.up.set(0,cos(tilt),sin(tilt));
    lens.lookAt(origin);lens.rotateZ(swivel);lens.updateMatrixWorld(true);
  }
  function project(x,y,h){
    p.set(x,y,h).project(lens);return [p.x,-p.y]
  }
  function pos(i,u){return project(i?-u:u,.30*u,(i?16:4)*.05+.15*u)}
  const colors=['#23baff','#ff781e'],pale=['#9fefff','#ffd183'];
  // Both camera and space views draw the same fixed samples, never reseed per frame.
  const points=[0,1].map(i=>{
    const r=seeded(450+i);
    return Array.from({length:3700},()=>[r()*2-1,(r()+r()+r()-1.5),r(),r(),r()*pi*2])
      .sort((a,b)=>a[0]-b[0])
  });
  function rail(i,end,scale,f,k,bright=1){
    if(end<=-1)return;
    const [x,y]=pos(i,-1),[X,Y]=pos(i,1);
    const length=Math.hypot(X-x,Y-y)*scale,left=length*(1+end)*.5;
    local(x*scale,y*scale,Math.atan2(Y-y,X-x),1,()=>{
      const color=colors[i],light=pale[i];
      c.globalAlpha*=bright;
      c.lineCap='round';
      // Smooth radial exposure profile. The leading edge has no separate moving light.
      const radius=(.064+.014*k)*scale;
      rect(0,-radius,left,2*radius,grad(-radius,2*radius,
        color+'00',color+'10',color+'93',color+'10',color+'00'));
      for(let [thick,a] of [[.025,.22],[.013,.4],[.007,.6],[.0035,.86]]){
        alpha(a*(1-.52*k),()=>line(0,0,left,0,thick>.009?color:light,scale*thick))
      }
      for(let j=0;j<6;j++){
        const pts=[],N=Math.ceil(left/8);
        for(let l=0;l<=N;l++){
          const u=l/N,t=u*left/length;
          pts.push(u*left,scale*(.005+.009*k)*sin(11*t+j)*sin(2*pi*t)*(.5+j*.17))
        }
        path(pts,light+'69',scale*.00165)
      }
      for(let [u,v,s,q,phase] of points[i]){
        if(u>end)break;
        const xp=(u+1)*length/2;
        const yp=v*(.006+.073*s**4+.045*k)*scale;
        const pulse=1+k*.36*sin(f*.12+phase);
        const a=c.globalAlpha;
        c.globalAlpha*=(.18+.77*q)*pulse/(1+.23*k);
        const size=(.00065+.0026*q**4)*scale*(1+.56*k);
        if(q>.995&&s>.37)spark(xp,yp,scale*(.006+.008*s)*pulse,light);
        else rect(xp,yp,size,size,q>.73?light:color);
        c.globalAlpha=a
      }
    })
  }
  function photo(f,live=false){
    c.drawImage(field,0,0);
    if(live){stick(f);return}
    camera(0);
    local(720,450,0,1,()=>add(()=>{
      for(let i of [0,1])rail(i,Math.min(1,(f-(i?720:360))/90),720,0,0)
    }))
  }
  function stick(f){
    const i=f>=630,u=(f-(i?720:360))/90;if(u< -1||u>=1)return;
    const col=colors[+i],x=720+720*(i?-u:u),y=450-216*u;
    // Grip, cuff and forearm follow the emitter; keep the tip exactly on the trajectory.
    local(x,y,(i?-.27:.27)+.055*sin(f*.13),1.24,()=>{
      add(()=>{glow(0,0,170,col,.78);glow(0,0,60,col,1.0)});
      const dir=i?-1:1;c.scale(dir,1);
      path([-18,93,12,98,25,159,66,304,154,850,-212,850,-15,148],
        grad(92,320,'#181d2a','#0d1326ed','#19213800'));
      path([-21,102,15,97,23,145,-26,155],grad(97,54,'#3f4055','#191e2b'));
      for(let j=-19;j<=12;j+=6)line(j,107,j,139,'#888ba74d',2);
      oval(-2,78,20,32,'#202132',-.3);
      rect(-5,0,10,102,'#c8d2cc',3);
      rect(-9,-4,18,71,col,6);rect(-4,-4,8,69,'#fffdf2',4);
      add(()=>glow(0,20,53,col,.77));
      for(let j=0;j<4;j++){
        local(-2,65+j*10,-.13,1,()=>rect(-12,0,34-j*2,12,
          grad(0,12,'#9d7766','#503e49','#312538'),6))
      }
      oval(-13,75,9,21,'#534152',.6);
      add(()=>{glow(0,70,43,col,.41);spark(0,0,17,pale[+i])})
    })
  }
  function space(f){
    // A shallower angle brings the projected endpoints too close on a phone.
    const k=ease(870,1004,f)*(1-ease(1261,1287,f)), theta=k*73*pi/180;
    const arc=sin(k*pi);
    const turn=.067*arc,scale=mix(600,408,k)-38*arc,y=mix(312,458,k)+75*arc;
    camera(theta,turn);
    const xy=(x,y,h)=>project(x,y,h).map(v=>v*scale);
    local(640,y,0,1,()=>{
      const A=xy(-1,.625,0),B=xy(1,.625,0),D=xy(-1,-.625,0);
      group(()=>{
        c.transform((B[0]-A[0])/1440,(B[1]-A[1])/1440,
          (D[0]-A[0])/900,(D[1]-A[1])/900,...A);
        c.drawImage(field,0,0);
        rect(0,0,1440,900,rgb(2,9,24,.69*k))
      });
      alpha(k,()=>{
        for(let j=-5;j<=5;j++){
          const col=j?'#80ccff32':'#afe2ff72';
          line(...xy(j/5,.625,0),...xy(j/5,-.625,0),col,1);
          line(...xy(-1,j/8,0),...xy(1,j/8,0),col,1)
        }
        // Faint projections onto the original photo plane.
        for(let i of [0,1]){
          const s=i?-1:1;
          line(...xy(-s,-.30,0),...xy(s,.30,0),colors[i]+'a0',2);
          for(let l=-5;l<=5;l++){
            let u=l/5;
            line(...xy(s*u,.30*u,0),...xy(s*u,.30*u,(i?.80:.20)+u*.15),colors[i]+'30',1)
          }
        }
        oval(0,0,18,7,'#c8eeff50');dot(0,0,3,ivory);
        line(0,0,...xy(0,0,1),'#ccedffd4',2)
      });
      const dim=ease(1020,1035,f)*(1-ease(1095,1108,f));
      add(()=>{rail(0,1,scale,f,k);rail(1,1,scale,f,k,1-.75*dim)});
      const start=xy(0,0,1),blue=xy(0,0,.2),orange=xy(0,0,.8);
      const tag=(t,x,y,size,color)=>shadow(7,0,1,'#030a16',()=>label(t,x,y,size,color));
      if(f<1185)alpha(ease(930,963,f),()=>{
        tag('0秒',-47,18,28,'#c6e2ea');tag('20秒',start[0]-58,start[1]-14,28,'#c6e2ea')
      });
      function marker(i,n,at){
        const a=ease(n,n+6,f)*(1-ease(1279,1289,f));
        if(!a)return;
        local(at[0],at[1],0,a,()=>{
          const col=i?gold:cyan;
          glow(0,0,68,colors[i],.72);
          if(i){
            for(let [l,cl] of [[20,ivory],[16,col],[12,'#381a16']])
              path([0,-l,l,0,0,l,-l,0],cl)
          }else{dot(0,0,16,'#edfcff');dot(0,0,14,cyan);dot(0,0,11,'#0a1527')}
          if(f<1185){
            rect(-142,-24,105,48,'#071329ed',12);
            tag(i?'16秒':'4秒',-90,0,34,col)
          }
        })
      }
      marker(0,1020,blue);marker(1,1095,orange);
      if(f>=1185&&f<1260){
        const t=orange[1],b=blue[1],m=(t+b)/2;
        path([25,t,51,t,51,m-10,61,m,51,m+10,51,b,25,b],ivory,2.5);
        tag('相差12秒',198,m,49,ivory)
      }
    })
  }
  return {photo,space};
}
