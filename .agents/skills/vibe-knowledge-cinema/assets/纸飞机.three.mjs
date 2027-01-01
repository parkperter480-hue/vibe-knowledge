// 150 frames. The geometry is fixed; only a camera move brings the folds into register.
import {seeded,glowPoints,trail} from '/particles.mjs';

export function setup({canvas,width,height,THREE:T}) {
  const renderer=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});
  renderer.setSize(width,height,false);
  const scene=new T.Scene();
  const camera=new T.OrthographicCamera(-16/3,16/3,3,-3,.1,60);
  const v=(...p)=>new T.Vector3(...p);
  const smooth=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x);};
  const rng=seeded(419), dust=seeded(811);
  const bg=new T.Mesh(new T.PlaneGeometry(128/9,8),new T.ShaderMaterial({
    depthTest:false,depthWrite:false,
    vertexShader:'varying vec2 p; void main(){p=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:'varying vec2 p; void main(){vec2 q=(p-vec2(.48,.56))*vec2(1.4,1.);float k=exp(-5.*dot(q,q));gl_FragColor=vec4(mix(vec3(.018,.036,.09),vec3(.055,.145,.205),k),1.);}'
  }));
  bg.position.z=-20;
  bg.renderOrder=-1;
  scene.add(camera); camera.add(bg);
  const stars=glowPoints(T,Array.from({length:1600},()=>({
    xyz:[(dust()-.5)*13,(dust()-.5)*7,(dust()-.5)*11],
    color:dust()<.1?0xffc68b:0x9ac9ee,size:2+8*dust()**4,alpha:.12+dust()*.32
  })),height);
  scene.add(stars);

  // Anamorphic projection: sample a folded silhouette, then distribute its grains in depth.
  const tip=[2.61,1.5], tail=[-2.62,.12], hinge=[-.98,-.44],
        tuck=[-.84,-1.45], seam=[-.28,-.94], wing=[.57,-1.10];
  const points=[];
  function triangle(a,b,c,n,color,alpha) {
    for(let i=0;i<n;i++) {
      let u=rng(),w=rng();
      if(u+w>1){u=1-u;w=1-w;}
      const xy=a.map((x,j)=>x+(b[j]-x)*u+(c[j]-x)*w);
      points.push({xyz:[...xy,4.9*rng()-2.45],color,size:3+rng()*5,alpha:alpha*(.4+.6*rng())});
    }
  }
  triangle(tail,hinge,tip,2800,0x74dcff,.67);
  triangle(hinge,tuck,tip,1200,0xffac4b,.58);
  triangle(tuck,seam,tip,650,0xc38247,.46);
  triangle(seam,wing,tip,2200,0xb2edff,.79);
  for(const [a,b,c] of [[tail,tip,0x98e8ff],[tail,hinge,0x73d5ff],[hinge,tip,0xffd196],
                         [hinge,tuck,0xffc480],[tuck,seam,0xfac288],[tuck,tip,0x76daff],
                         [seam,wing,0x97ebff],[wing,tip,0xc2f3ff]]) {
    const n=Math.ceil(Math.hypot(a[0]-b[0],a[1]-b[1])*37);
    for(let i=0;i<n;i++) {
      points.push({xyz:[...a.map((x,j)=>x+(b[j]-x)*i/n),4.9*rng()-2.45],
                   color:c,size:9+rng()*4,alpha:.92});
    }
  }
  const plane=glowPoints(T,points,height);
  scene.add(plane);
  const path=new T.CatmullRomCurve3([v(-5,-.45,-1),v(-3,.45,.6),v(-2,-.8,1.8),
                                     v(...hinge,0),v(...tip,0)]);
  const a=v(...hinge,0), b=v(...tip,0);
  const pointAt=f=>f<84?path.getPoint(.75*smooth((f+10)/94)):
    a.clone().lerp(b,smooth((f-84)/36));
  const pen=trail(T,{height,count:80,duration:17,size:20});
  const head=glowPoints(T,[{xyz:[0,0,0],size:68,color:0xffae49,alpha:.52},
                           {xyz:[0,0,0],size:22,color:0xffefc7,alpha:1}],height);
  scene.add(pen.cloud,head);
  return f=>{
    const k=smooth((f-8)/84), theta=(1-k)*1.25;
    camera.position.set(10*Math.sin(theta),-.32+1.64*(1-k),10*Math.cos(theta));
    camera.lookAt(0,-.32,0);
    camera.zoom=.85+.15*k;
    camera.updateProjectionMatrix();
    plane.material.uniforms.gain.value=.45+.55*k;
    pen.update(f,pointAt);
    pen.cloud.material.uniforms.gain.value=.24*(1-smooth((f-114)/12));
    head.position.copy(pointAt(f));
    head.material.uniforms.gain.value=1+.85*Math.exp(-(((f-120)/4)**2));
    renderer.render(scene,camera);
  };
}
