// Alternate live-side artwork, in 720p pixels about the moving tip.
// The two designs have their own finger positions, wrist axes and sleeve silhouettes.
function stick(f){
  const amber=f>=630, u=(f-(amber?720:360))/90;
  if(u< -1 || u>=1)return;
  const x=720+720*(amber?-u:u), y=450-216*u;
  const angle=(amber?-.27:.27)+.055*sin(f*.13);
  const light=amber?'#ff9226':'#20c7ff', rim=amber?'#ffe5a2':'#bcfbff';
  const edge=amber?'#64383c':'#71405b', crease=amber?'#a65640':'#be7480';
  function shape(d,fill,stroke=edge,w=1.05){
    const p=new Path2D(d);
    if(fill){c.fillStyle=fill;c.fill(p)}
    if(stroke){c.lineWidth=w;c.strokeStyle=stroke;c.stroke(p)}
  }
  const pen=(d,color,w=1)=>shape(d,null,color,w);
  const shade=(d,color)=>shape(d,color,null);
  function wand(){
    // Same prop for both students. The collar casts a small shadow behind the fingers.
    rect(-5,45,10,66,across(-5,10,'#181731','#797997','#272941','#17172f'),2);
    rect(-4.4,-3,8.8,53,across(-4.4,8.8,light,rim,'#fffff3',rim,light),4);
    rect(-1.8,-2,3.6,51,'#fffeef',2);
    rect(-5.3,46,10.6,7,grad(46,7,rim,'#9492a9','#1d1c37'),1.5);
    line(-4.7,50,4.7,50,rim,.9);
    add(()=>{glow(0,20,24,light,.76,1.65);spark(0,1,11,rim)})
  }
  function blueHand(){
    // Side of the thumb supports the shaft behind the curled index.
    shape('M8 104 C-5 99 -13 87 -16 75 Q-19 69 -16 62 L-10 53 C-6 47 0 51 -2 57 L-5 68 Q-3 73 6 77 L25 82Z',
      grad(51,44,'#fff1e4','#f5b7a8','#ac556c'));
    pen('M-16 69 Q-17 65 -10 54',rim,1.5);
    wand();
    // Each knuckle follows its own arc. Leave the handle visible in the gaps.
    shape('M-3 89 L12 72 L23 65 Q30 74 30 81 Q32 87 29 91 Q29 98 25 104 C21 111 16 114 16 123 L22 157 L-4 159 C-5 142 -2 124 -4 114 Q-6 106 -9 100 Q-11 94 -3 89Z',
      across(-9,40,'#f1aca0','#ffe5d2','#ffcebd','#e59298'));
    shade('M-8 92 L19 84 L28 90 Q28 102 18 109 L12 118 Q14 108 9 107 Q-3 103 -8 92Z',grad(87,31,'#c2657700','#c2657754','#c2657700'));
    pen('M-6 109 Q-2 120 -4 136','#ffe4d0',1.4);
    pen('M11 110 Q7 116 7 123 M0 116 L2 130','#b66a776e',.67);
    // Fade the shadow into the hand instead of outlining the finger base.
    function digit(outer, underside, tint, nail, shine, creaseLine){
      shape(outer,tint,edge,.95);
      shade(underside,across(-10,28,'#b35c775a','#b35c775a','#b35c7700'));
      pen(shine,'#fff6eb',1.15);
      shape(nail,'#ffd9d6','#c7828e',.58);
      pen(creaseLine,'#ac5e6c97',.7);
    }
    c.save();
    c.translate(0,2);
    digit('M18 70 Q15 61 10 54 L6 50 L-2 51 C-7 51 -9 46 -5 44 L3 42 Q8 40 12 43 L20 51 Q23 54 24 59 L28 72',
      'M-4 50 L7 47 L17 58 L21 68 L18 70 L10 54 L6 50Z',
      grad(42,30,'#fff3df','#ffdbcd','#f0a8a8'),
      'M-5 47 Q-5 45 -2 45 L2 44 Q4 45 3 48 L-2 49 Q-5 49 -5 47Z',
      'M-4 45 L4 42 Q8 41 11 44 L17 50','M8 47 L11 44 M10 49 L12 47 M19 58 L22 56');
    c.restore();
    digit('M13 86 Q9 76 3 69 L-7 68 C-13 68 -15 62 -10 60 L4 58 Q8 57 11 60 Q15 64 21 68 C26 72 27 77 30 81',
      'M-10 66 L5 66 L11 72 L21 83 L13 86 Q9 76 3 69 L-7 68Z',
      grad(59,27,'#ffefdb','#ffcebe','#efa4a4'),
      'M-11 64 Q-10 62 -7 62 L-3 62 Q-1 64 -3 66 L-8 67 Q-11 67 -11 64Z',
      'M-9 61 L3 59 Q7 58 10 61 L15 65','M6 65 L9 62 M9 66 L11 65 M21 77 L23 75');
    digit('M6 94 Q2 88 -2 80 L-11 78 C-16 77 -16 71 -11 71 L2 70 Q6 70 8 73 L16 81 Q24 87 26 91',
      'M-13 76 L0 77 L7 85 L14 92 L6 94 L-2 80 L-11 78Z',
      grad(70,24,'#ffe9d7','#ffcdba','#efa7a4'),
      'M-13 74 Q-12 72 -9 72 L-5 73 Q-4 75 -6 77 L-11 76 Q-13 76 -13 74Z',
      'M-11 72 L1 71 Q5 71 7 74 L12 79','M3 77 L6 74 M14 86 L16 84');
    digit('M-8 102 Q-11 97 -14 93 L-20 86 C-23 82 -20 79 -16 81 L-7 86 Q-3 88 0 91 Q5 95 15 97',
      'M-20 85 L-8 94 L-3 99 L4 103 Q-6 102 -10 98Z',
      grad(81,22,'#ffebd9','#ffc9b6','#f1a69f'),
      'M-20 83 Q-19 81 -16 82 L-12 85 L-14 88 Q-18 87 -20 83Z',
      'M-18 82 L-7 87 Q-3 89 0 92','M-9 91 L-7 89 M15 102 L20 98');
    add(()=>glow(3,48,31,light,.25));
    // Two turns of the hair tie, with a small star charm that echoes the programme.
    pen('M-5 127 Q6 131 17 126','#362238',3.25);
    pen('M-5 130 Q4 134 17 128','#633352',1.8);
    pen('M-5 126 Q1 128 6 128','#d68190',.75);
    local(14,131,.18,1,()=>{
      dot(0,-1,1.8,'#ffd27d');
      path([0,0,1.5,3.1,4.7,3.6,2.4,5.9,3,9,0,7.4,-3,9,-2.4,5.9,-4.7,3.6,-1.5,3.1],'#ffdf99')
    });
    local(8,145,-.055,1,()=>{
      shape('M-15 7 Q-23 15 -23 34 L-27 45 L-23 54 L-30 270 L39 270 L25 34 L20 17 L14 6Z',
        across(-24,50,'#395677','#829bc0','#adc3dd','#5f789f','#394967'),'#172646',1.15);
      shade('M-22 36 L-10 20 L1 15 L-13 19 L-17 28Z M22 28 L8 18 L18 35 L14 40 L22 48Z','#394c7688');
      shape('M-17 -3 Q-4 3 15 -4 L18 12 Q-3 20 -19 12Z',
        across(-18,36,'#697a9b','#d4ddec','#a2b7d4','#687da0'),'#394766',1.1);
      pen('M-16 1 Q-3 7 15 0 M-17 5 Q-3 11 16 4','#3c506d',1.6);
      pen('M-16 -2 Q-2 4 14 -3','#dcf9ff',1.4)
    })
  }
  function amberHand(){
    // Three-quarter power grip. Hand and wrist are drawn at a different angle from blue.
    shape('M-20 146 L-20 114 Q-27 102 -27 92 L-24 72 Q-23 64 -14 60 Q2 52 18 57 L25 74 L22 103 Q15 113 12 119 L17 141Z',
      across(-26,49,'#e79868','#efad76','#cf7753','#88434a'));
    shade('M-19 104 Q4 111 22 95 L20 107 Q15 112 12 119 Q3 111 -18 116Z','#8539488f');
    pen('M-20 111 L-19 128','#ffc48d',1.7);
    pen('M-13 112 Q-7 116 2 115 M6 118 L10 133',crease,.8);
    wand();
    // Offset knuckles, tapering distal joints and cast shadows under the thumb.
    shape('M-6 94 C-10 93 -11 98 -9 102 Q-7 107 1 108 L13 109 Q21 107 20 100 Q20 96 15 95Z',
      grad(94,15,'#eca16a','#db845b','#ac5245'));
    shape('M-6 82 Q-13 84 -10 91 Q-10 95 -2 96 L15 98 Q24 98 24 90 L22 84 Q19 82 15 82Z',
      grad(82,16,'#ffba80','#ec9261','#bb5d49'));
    shape('M-4 71 Q-11 71 -10 79 Q-9 84 -2 85 L18 86 Q27 86 26 78 C26 71 23 68 15 68Z',
      grad(68,19,'#ffce88','#f29b63','#c06148'));
    shape('M-5 56 Q-9 61 -7 69 L-1 72 L18 71 Q27 71 25 64 C23 55 15 53 10 54Z',
      grad(53,19,'#ffe6a6','#f6ae6a','#db7850'));
    pen('M4 55 Q20 51 24 63 M17 72 Q23 71 25 76 M10 86 L18 87','#ffe5ad',1.2);
    pen('M15 59 L16 64 M13 75 Q15 78 14 81 M11 89 L11 93 M8 101 L8 105',crease,.84);
    shape('M-8 91 Q-10 87 -7 86 L-2 87 L-2 93 Q-7 94 -8 91Z','#efae85',crease,.6);
    shape('M-7 101 Q-8 98 -6 97 L-1 98 L-1 104 Q-6 104 -7 101Z','#e59c76',crease,.6);
    shade('M-23 95 Q-11 97 0 81 L10 76 Q15 72 10 65 L-6 64 L-24 80Z','#67283e80');
    shape('M-24 103 Q-30 91 -28 82 L-23 68 Q-20 63 -14 61 L2 58 C11 57 12 66 7 70 L-7 78 Q-11 82 -11 90',
      grad(58,43,'#ffdb96','#ffba75','#e98c55','#c7694e'),edge,1.25);
    pen('M-27 83 L-22 69 Q-20 64 -13 62 L1 59',rim,1.6);
    shape('M-3 62 L4 60 Q10 61 6 66 L0 70 L-4 68Z',grad(60,10,'#ffe0ac','#ec9a73'),crease,.69);
    pen('M-17 69 L-14 73 M-14 68 L-12 70 M-22 96 L-14 101',crease,.8);
    add(()=>glow(0,50,39,light,.24));
    local(-4,126,-.16,1,()=>{
      shape('M-21 10 Q-34 21 -30 38 L-36 56 L-39 300 L48 300 L33 48 L29 37 Q32 17 22 11Z',
        across(-32,67,'#bd7956','#665269','#29304e','#121b36'),'#101629',1.5);
      shade('M-30 36 L-20 22 L8 19 L-15 29 L-4 29 L-23 46 L-14 31Z M29 31 L9 23 L30 39Z','#171b35ac');
      pen('M-32 49 L-23 37 M-26 25 L-17 18','#dfa06a',1.6);
      shape('M-23 -6 Q-11 -1 22 -7 L24 14 Q3 21 -25 15Z',
        across(-24,48,'#9c6d57','#51485c','#27304b','#19203c'),'#101831',1.3);
      for(let i=-21;i<22;i+=3)line(i,-3,i*1.06,14,'#d8c6b543',.66);
      pen('M-22 -4 Q-6 1 21 -6','#ffdaab',1.25);
      pen('M-23 6 Q0 11 22 5','#e9cdaa',2.3)
    })
  }
  local(x,y,angle,1440/520,()=>{
    c.lineCap='round';c.lineJoin='round';
    add(()=>{glow(0,11,76,light,.64);glow(0,28,41,light,.46,1.3)});
    if(amber){c.scale(-1,1);amberHand()}
    else blueHand()
  })
}
