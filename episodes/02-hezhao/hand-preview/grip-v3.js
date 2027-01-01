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
  const extension=26; // Grip moves along the shaft, the tracked tip stays fixed.
  function wand(){
    // Same prop for both students. The collar casts a small shadow behind the fingers.
    rect(-5,45,10,66,across(-5,10,'#181731','#797997','#272941','#17172f'),2);
    rect(-4.4,-3-extension,8.8,53+extension,across(-4.4,8.8,light,rim,'#fffff3',rim,light),4);
    rect(-1.8,-2-extension,3.6,51+extension,'#fffeef',2);
    rect(-5.3,46,10.6,7,grad(46,7,rim,'#9492a9','#1d1c37'),1.5);
    line(-4.7,50,4.7,50,rim,.9);
    add(()=>{glow(0,20-extension/2,24,light,.76,2.15);spark(0,1-extension,11,rim)})
  }
  function blueHand(){
    // Thumb presses from behind. Its tip shows through the gap below the index.
    shape('M4 102 Q-11 90 -14 76 C-16 70 -17 64 -14 59 L-10 49 Q-7 44 -4 46 C0 48 -5 57 -5 61 Q-4 70 4 76 L24 84Z',
      grad(46,46,'#ffe9dc','#f4ac9e','#9a4d69'));
    pen('M-15 64 L-10 51 Q-8 46 -6 47',rim,1.4);
    wand();
    // The palm starts lower down, so the proximal phalanges remain visible.
    shape('M-6 92 Q4 86 13 79 L20 71 L26 69 Q30 74 29 82 Q31 86 28 92 Q28 98 22 105 C18 111 15 116 16 124 L22 157 L-4 159 C-5 142 -2 124 -4 114 C-6 106 -10 103 -10 97Z',
      across(-10,40,'#f0a998','#ffe4d2','#ffcebd','#e59298'));
    shade('M-8 93 L20 84 L27 90 Q27 101 18 109 L12 118 Q13 108 7 106 Q-3 103 -8 93Z',grad(87,31,'#c2657700','#c2657754','#c2657700'));
    pen('M-6 109 Q-2 120 -4 136','#ffe4d0',1.4);
    pen('M11 110 Q7 116 7 123 M0 116 L2 130','#b66a776e',.67);
    function digit(contour, shadow, tint, nail, highlight, joints){
      shape(contour,tint,edge,.86);
      shade(shadow,grad(62,34,'#b35c775a','#b35c7750','#b35c7700'));
      pen(highlight,'#fff6eb',.95);
      shape(nail,'#ffdbdc','#bd7884',.54);
      pen(joints,'#ab5e6da3',.63);
    }
    // Stagger the joints and taper each fingertip independently of the wrist.
    digit('M20 72 Q16 64 14 57 L9 48 L-1 42 C-5 40 -4 35 1 36 L12 41 Q15 42 17 46 L22 55 Q24 58 24 61 L29 77',
      'M-2 41 L10 46 L16 56 L22 69 L20 72 L14 57 L9 48Z',
      grad(36,40,'#fafff8','#ffe1cc','#f5aeaa'),
      'M-2 39 Q-2 36 1 37 L6 39 Q7 41 4 42 L0 41Z',
      'M0 37 L11 42 Q14 43 16 47 L20 54','M11 46 L14 44 M17 59 L22 57');
    digit('M16 84 Q12 76 8 71 L3 63 L-8 59 C-13 57 -12 52 -7 53 L6 56 Q9 56 11 59 L19 68 Q24 72 29 81',
      'M-9 58 L5 61 L12 71 L20 81 L16 84 L8 71 L3 63Z',
      grad(53,31,'#fff2df','#ffd0c0','#f4aea9'),
      'M-10 56 Q-10 53 -7 54 L-2 55 Q0 57 -3 59 L-8 58Z',
      'M-8 54 L5 57 Q8 57 10 60 L17 68','M6 62 L9 59 M16 74 L19 71');
    digit('M9 94 Q4 89 1 83 L-4 75 L-14 71 C-18 69 -17 65 -13 65 L0 69 Q2 69 5 72 L13 82 Q18 87 24 91',
      'M-15 70 L-3 73 L4 82 L14 92 L9 94 L1 83 L-4 75Z',
      grad(65,29,'#ffefdc','#ffcdbb','#efa7a4'),
      'M-15 68 Q-15 65 -12 66 L-8 68 Q-7 70 -9 71 L-14 69Z',
      'M-13 66 L-1 70 Q2 70 4 73 L10 80','M-1 75 L2 72 M10 86 L13 83');
    digit('M-8 102 Q-13 96 -15 90 L-21 79 C-23 75 -20 73 -17 76 L-9 86 Q-5 91 0 93 Q6 97 13 98',
      'M-20 78 L-11 90 L0 102 L-8 102 L-15 90Z',
      grad(75,28,'#ffebd9','#ffc9b6','#f1a69f'),
      'M-20 78 Q-21 75 -18 76 L-15 80 L-17 82Z',
      'M-19 76 L-9 85 Q-6 89 -2 91','M-13 89 L-10 87 M14 103 L18 99');
    add(()=>glow(3,44,31,light,.26));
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
    // Three-quarter view. The palm turns away underneath the ring finger.
    shape('M-20 146 L-20 114 C-21 108 -27 101 -26 90 L-21 80 Q-18 75 -12 71 L13 60 L24 72 L20 99 C19 109 12 112 12 121 L17 141Z',
      across(-26,49,'#e79764','#f1ac71','#d37855','#914449'));
    shade('M-16 94 Q4 91 24 81 L19 103 Q14 114 8 113 Q-10 109 -16 94Z',
      grad(90,25,'#70364c00','#7734478a','#8c414300'));
    pen('M-21 111 Q-19 119 -19 128','#ffc48d',1.5);
    pen('M-13 112 Q-6 116 1 115 M7 117 L10 133','#a65640a9',.8);
    wand();
    // Pinky releases first. The other fingertips wrap successively closer to the shaft.
    shape('M-7 95 Q-6 92 -1 93 L9 96 C15 96 21 98 19 104 Q18 110 12 110 L4 108 Q1 107 -3 103 C-6 101 -9 99 -7 95Z',
      grad(93,17,'#ffc18a','#e28d60','#b5594c'),edge,.9);
    shape('M-6 97 Q-4 94 -1 96 L2 99 Q2 102 -1 102 Q-5 100 -6 97Z','#f7b78a',crease,.64);
    pen('M6 102 L4 105 M11 103 L10 106','#aa5346b0',.76);
    shape('M-11 84 C-9 81 -5 81 0 82 L11 84 Q19 83 23 87 C27 91 24 99 19 100 Q13 101 7 98 Q2 98 -4 94 Q-14 90 -11 84Z',
      grad(81,20,'#ffc187','#f4a16c','#c66149'),edge,.94);
    shape('M-10 86 Q-9 83 -6 84 L-1 86 L-2 91 Q-7 91 -10 86Z',
      grad(84,7,'#ffd1a0','#eb9a77'),crease,.6);
    pen('M5 89 Q6 92 4 94 M12 91 L11 96 M14 92 L13 94',crease,.73);
    pen('M15 86 Q21 86 23 90','#ffca8b',1.1);
    shape('M-10 74 Q-9 70 -4 70 L7 70 Q14 67 19 69 C24 71 29 74 28 80 Q27 87 21 87 L13 84 Q10 83 7 84 Q4 85 -4 82 Q-12 80 -10 74Z',
      grad(69,19,'#ffd48d','#f6a764','#c86747'),edge,1);
    pen('M13 75 Q15 78 13 80 M16 77 L16 79 M6 78 L6 80',crease,.76);
    pen('M15 69 Q22 69 27 77',rim,1.15);
    // Index arches over the collar with the second knuckle just beyond the grip.
    shape('M-6 64 Q-7 59 -3 56 L8 51 C12 49 16 50 19 53 L25 60 C31 68 25 74 19 71 Q15 69 11 65 L2 69 Q-6 71 -6 64Z',
      grad(49,24,'#ffe8ac','#ffbb78','#dd7a4d'),edge,1);
    pen('M-2 57 L9 52 Q14 50 18 54 L23 60',rim,1.35);
    pen('M10 60 Q12 57 15 57 M13 61 L16 59 M21 65 L23 63','#b95e45b5',.8);
    // Opposing thumb crosses the index obliquely. Feather the shadow into the thenar.
    shade('M-14 94 Q-10 93 -5 82 L8 74 Q14 69 8 62 L-7 65 L-20 83Z',
      grad(65,33,'#68303ba6','#7437448a','#863b4200'));
    shape('M-23 104 C-29 94 -28 85 -24 78 Q-22 73 -17 70 L-10 66 L-2 59 C3 55 10 57 9 63 Q9 67 5 70 L-5 79 Q-11 84 -13 94',
      grad(57,44,'#ffe2a5','#ffbf7c','#ec955e','#e29460'),edge,1.05);
    pen('M-26 87 Q-25 76 -16 71 L-10 68 L0 59',rim,1.4);
    shape('M-2 63 L3 59 C7 58 9 62 6 65 L2 69 Q-2 69 -3 65Z',
      grad(59,11,'#ffe6ba','#f29d7b'),crease,.68);
    pen('M-10 70 Q-8 70 -6 74 M-12 72 L-10 74 M-21 96 Q-18 101 -13 102',crease,.78);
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
    c.translate(0,extension);
    if(amber){c.scale(-1,1);amberHand()}
    else blueHand()
  })
}
