// Inserted inside tracks() in the independent preview scene.
// (0,0) is the tracked tip. Units below are pixels in one half of the 720p layout.
function stick(f){
  const warm=f>=630, u=(f-(warm?720:360))/90;
  if(u< -1 || u>=1)return;
  const x=720+720*(warm?-u:u), y=450-216*u;
  const tilt=(warm?-.27:.27)+.055*sin(f*.13);
  const light=warm?'#ff8c28':'#28c5ff', rim=warm?'#ffe2a1':'#aff4ff';
  const outline=warm?'#632c36':'#492b46',crease=warm?'#ac5940':'#965661';
  const skin=warm?['#ffdaa1','#ef9c66','#c56849','#914039']:
                  ['#ffdbbe','#efaa8d','#c77c72','#904f60'];
  const sleeve=warm?['#95614e','#52445c','#2a2941','#1a1c34']:
                    ['#4986a9','#305783','#1a3256','#0c1e39'];
  local(x,y,tilt,1440/520*(warm?.95:.90),()=>{
    if(warm)c.scale(-1,1);
    c.lineCap='round';c.lineJoin='round';
    const shape=(d,fill,stroke=outline,w=1.45)=>{
      const p=new Path2D(d);
      if(fill){c.fillStyle=fill;c.fill(p)}
      if(stroke){c.lineWidth=w;c.strokeStyle=stroke;c.stroke(p)}
    };
    const pen=(d,color,w=1)=>shape(d,null,color,w);
    add(()=>{glow(0,12,83,light,.64);glow(0,32,43,light,.53,1.35)});
    // Palm and the narrow wrist behind the shaft. The wrist leads into an actual sleeve.
    shape('M-23 151 Q-19 132 -23 114 C-29 102 -34 92 -32 81 Q-30 65 -20 61 Q-14 57 -7 59 L7 56 Q24 56 27 73 L22 103 Q19 114 13 119 L17 148 Z',
      across(-32,55,skin[2],skin[1],skin[2],skin[3]));
    shape('M-24 108 Q-5 121 19 105 Q14 117 9 118 Q-10 118 -19 124 Z',skin[3]+'a8',null);
    pen('M-21 115 Q-19 125 -20 135',skin[0],1.9);
    pen('M-12 117 Q-4 122 4 120',crease,.95);
    // Rib knit school jacket, double woven stripe and a folded seam.
    local(-3,131,warm?-.18:.085,1,()=>{
      shape('M-24 9 Q-36 19 -32 32 L-37 47 Q-38 62 -37 76 L-46 340 L43 340 L34 64 L31 42 Q37 34 31 25 L23 8Z',
        across(-38,74,...sleeve),'#0a1429',2);
      shape('M-31 19 L-23 12 Q-14 19 18 16 L-5 31 L17 28 L-22 47 L-7 28 Z','#0b153866',null);
      pen('M-31 32 Q-25 28 -10 22 M-35 58 Q-33 43 -21 39',sleeve[0],2);
      pen('M30 27 Q27 31 13 37 M27 46 L6 55','#080e2580',3);
      shape('M-24 -6 Q-8 -3 21 -7 L26 15 Q6 22 -28 17 Z',
        across(-26,52,...sleeve),'#10192e',1.6);
      for(let j=-21;j<22;j+=4)line(j,-3,j*1.1,16,'#b1bac533',.85);
      pen('M-23 -2 Q-2 1 20 -3',rim,1.4);
      pen('M-24 6 Q0 10 22 5',warm?'#f0c49d':'#c3e5f7',2.8);
      pen('M-24 11 Q0 15 23 10',warm?'#d89c7b':'#94c7ea',1.1)
    });
    // Diffuser, locking collar and a short dark handle. The lit end stays at the original P.
    rect(-7,47,14,72,across(-7,14,'#1d1b34','#8b8590','#35273d','#110f24'),3);
    rect(-6,-3,12,58,across(-6,12,light,rim,'#fffff3',rim,light),5);
    rect(-2.6,-2,4.5,55,'#fffeef',3);
    rect(-7.6,49,15.2,8,grad(49,8,rim,'#7b899c','#22233e'),1.8);
    line(-6,54,6,54,rim,1);
    add(()=>{glow(0,27,25,light,.85,1.75);spark(0,1,12,rim)});
    // The four bent fingers overlap the handle. Fingertips shorten towards the little finger.
    function curled(x0,y0,width,h,angle){
      local(x0,y0,angle,1,()=>{
        c.scale(width/40,h/15);
        shape('M0 6 C0 1 5 -1 10 -1 L24 -2 Q32 -3 37 1 Q43 5 39 12 Q36 16 28 15 L8 15 C2 15 -1 11 0 6Z',
          grad(-2,18,...skin),outline,1.35);
        shape('M27 0 Q32 6 27 12 Q37 14 39 8 Q40 2 34 1 Z',skin[2]+'8c',null);
        pen('M6 1 Q15 0 26 0 Q32 -1 36 2',skin[0],1.3);
        pen('M21 2 Q24 4 22 9 M30 3 L30 6',crease,.91);
        shape('M3 6 Q3 3 10 3 L13 4 L13 10 Q5 12 3 9Z',
          grad(3,7,'#ffd4b4','#db8e7a'),crease,.72)
      })
    }
    curled(-7,98,31,12,.12);
    curled(-9,85,37,14,.05);
    curled(-11,71,41,15,-.02);
    curled(-11,57,40,15,-.055);
    // Thumb crosses the first two fingers. Keep a cool/hot reflected edge at the knuckle.
    shape('M-27 101 Q-19 110 -8 96 L0 83 Q17 81 16 73 L10 67 L-21 78Z','#57223566',null);
    shape('M-27 100 C-34 90 -32 81 -28 74 Q-24 66 -18 65 L3 61 Q13 59 13 67 Q14 73 6 76 L-6 80 Q-11 84 -12 92',
          grad(60,41,skin[0],skin[1],skin[1],skin[2]),outline,1.6);
    pen('M-28 78 Q-23 66 -17 66 L4 62',rim,1.95);
    pen('M-16 71 Q-13 72 -13 76 M-23 99 Q-19 104 -13 105',crease,1.1);
    shape('M1 64 L8 63 Q13 64 11 69 Q10 72 3 73 L0 70Z',
      grad(63,9,'#ffebcf','#edab92'),crease,.85);
    pen('M-29 79 Q-32 89 -27 95',skin[0],1.1);
    add(()=>{glow(-5,52,43,light,.26);glow(11,52,22,light,.22)})
  })
}
