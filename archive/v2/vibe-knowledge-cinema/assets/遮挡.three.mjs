export function setup({canvas, width, height, THREE: T}) {
  const renderer = new T.WebGLRenderer({canvas, antialias:true, preserveDrawingBuffer:true});
  renderer.setSize(width,height,false);
  const scene = new T.Scene();
  scene.background = new T.Color(0x0c1928);
  const eye = new T.PerspectiveCamera(35,width/height,.1,50);
  eye.position.set(0,1.35,7);
  eye.lookAt(0,0,0);
  const light = new T.DirectionalLight(0xffedcd,3);
  light.position.set(-3,4,2);
  scene.add(light, new T.HemisphereLight(0xd7efff,0x384667,1.4));
  const ball = (radius,color) => new T.Mesh(new T.SphereGeometry(radius,64,40),
    new T.MeshStandardMaterial({color,roughness:.65}));
  const core = ball(.89,0x4193a1), bead = ball(.24,0xffbb4a);
  const path = new T.Mesh(new T.TorusGeometry(2.05,.009,8,160),
    new T.MeshBasicMaterial({color:0x7591a3}));
  path.rotation.x = Math.PI/2;
  scene.add(path,core,bead);
  return f => {
    const a = 2*Math.PI*f/90;
    bead.position.set(2.05*Math.cos(a),0,2.05*Math.sin(a));
    renderer.render(scene,eye);
  };
}
