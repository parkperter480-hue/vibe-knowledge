// Stationery and hard surfaces. All props are procedural; no linked media.
function leafShadow(r){
  for(let j=0;j<6;j++){
    let x=r()*1800-150,y=-20,dx=(r()-.45)*260;
    for(let i=0;i<10;i++){
      line(x,y,x+dx,y+87,'#07102323',7);
      for(let k of [-1,1])oval(x+45*k,y+13,20+r()*19,55+r()*20,'#070e2340',-k*.88);
      x+=dx;y+=87
    }
  }
}
function desk(morning){
  const r=seeded(morning?128:217);
  rect(0,0,1600,1000,grad(0,1000,...(morning?
    ['#ae8367','#d7a673','#906654']:['#422b30','#724134','#361f26'])));
  for(let j=0;j<6000;j++){
    const x=r()*1800-170,y=r()*1000,dx=r()*390;
    line(x,y,x+dx,y-dx*.047,r()<.6?'#ffc9900d':'#240b190f',r()*2.8)
  }
  for(let y=0;y<1200;y+=190){
    line(0,y,1600,y-75,'#120f1d66',3);line(0,y+3,1600,y-72,'#ffd79753')
  }
  glow(morning?390:1080,280,870,morning?'#fff0bf':'#ffaf60',morning?.61:.45);
  path([0,0,190,0,955,1000,0,1000],'#0a203d46');
  const leaves=layer(1600,1000,()=>leafShadow(r));
  group(()=>{c.filter='blur(13px)';c.drawImage(leaves,0,0)});
  grain(1600,1000,16,r);
}
function pencil(){
  local(1090,709,-1.23,1,()=>{
    shadow(10,6,9,'#070611c8',()=>rect(0,0,490,22,'#142732',5));
    rect(20,0,470,22,grad(0,22,'#425962','#142836','#33434d','#030d13'),4);
    for(let x of [445,452,470])rect(x,0,4,22,grad(0,22,'#d08b54','#ffe5a9','#6c4130'));
    path([0,11,34,0,30,11,34,22],grad(0,22,'#ebc193','#c09367','#743d27'));
    path([0,11,11,7,11,15],ink)
  })
}
function petal(x,y,z,angle){
  local(x,y,angle,z,()=>{
    shadow(7,2,4,'#180d24ad',()=>{
      c.beginPath();c.moveTo(0,0);c.bezierCurveTo(14,-23,44,-16,38,-4);
      c.bezierCurveTo(47,13,15,19,0,0);c.fillStyle=grad(-13,25,'#ffdcc9','#edaaa2','#b96369');c.fill()
    });
    line(0,0,32,-4,'#fff1da99',1)
  })
}
function star(x,y,rad,phase=-pi*.57){
  const r=seeded(67);
  for(let j=0;j<3;j++){
    let pts=[];
    for(let k=0;k<=5;k++){
      const a=phase+k*pi*.8;
      pts.push(x+cos(a)*rad+r()*3,y+sin(a)*rad+r()*3)
    }
    path(pts,'#374e64bb',j?1.4:2.4)
  }
}
function printPhoto(photo,x,y,w,angle){
  local(x,y,angle,w/1440,()=>{
    shadow(30,8,18,'#0b0a16be',()=>rect(-751,-481,1502,1011,'#e7dcc6',4));
    rect(-751,-484,1502,1010,grad(-484,1010,'#fcf2d9','#edddc7','#fff0d7'),4);
    c.drawImage(photo,-720,-450);
    rect(-720,-450,1440,900,gradient(c.createLinearGradient(-580,-110,430,570),
      ['#ffd9cb06','#fff3d417','#ffefdd00']));
    rect(-751,522,1500,4,'#ae7c59a4')
  })
}
function stationery(text,open){
  const r=seeded(345);
  rect(0,0,940,315,grad(0,315,'#e3cfac','#f8ebc8','#ffefc9','#d5b78b'));
  rect(0,0,940,11,'#2f7075');rect(0,16,940,3,'#2f7075');
  for(let j=0;j<16;j++)dot(24+j*59,36,3,'#98734d88');
  for(let j=0;j<3;j++)rect(43,103+j*62,856,1,'#41788655');
  rect(0,259,940,1,'#56757499');
  for(let x=10;x<930;x+=12)rect(x,284,5,1.4,'#8459428f');
  for(let x of [42,862])for(let j=0;j<6;j++)rect(x+j*5,294,2+r()*2,12,'#2b555888');
  rect(0,0,940,315,across(398,109,'#55321b00','#79471320','#ffffd73a','#4c2f2000'));
  rect(428,15,2,296,'#5d35332a');rect(431,15,2,296,'#fffbee72');
  star(115,239,40);
  if(open){
    for(let [i,ch] of Array.from(text).entries()){
      local(482+(i-(Array.from(text).length-1)*.5)*61,153+r()*6,r()*.09-.045,1,()=>{
        label(ch,0,0,63,'#243a50','KaiTi',500)
      })
    }
    path([520,209,614,203,626,205,609,212,646,207],'#9948389e',2)
  }
  grain(940,315,19,r)
}
function fold(card,writing,f){
  // The strip curls along its horizontal crease. Each strip uses its own projected depth.
  let a=ease(1332,1394,f),x=mix(490,211,a),y=mix(201,411,a);
  local(x,y,mix(-.185,-.068,a),mix(.93,1.01,a),()=>{
    const depth=cos((1-a)*pi),arc=sin(a*pi);
    const front=f>=1395?writing:card;
    shadow(13+arc*18,5,9+arc*8,'#090917ac',
      ()=>rect(0,-238,940,238+77*Math.max(0,depth),'#e1cca8',3));
    c.drawImage(front,0,0,940,238,0,-238,940,238);
    if(depth<0){
      // Back of the flap faces the viewer. The crease bisects the pencilled star.
      const d=-depth*77;
      rect(0,-d-14,940,14,grad(-d-14,14,'#21152000','#2514255c'));
      rect(0,-d,940,d,grad(-d,d,'#fbe7bd','#e7cda5','#cfac81'));
      rect(0,-d,940,3,'#3a6969');rect(0,-d+7,940,1.5,'#3a6969');
      group(()=>{clip(0,-d,940,d);star(115,0,40)});
    }else{
      // Turn the lower 77 pixels outward, accounting for the arc of each strip.
      const bend=u=>u*(depth+.08*arc*(1-u/77)*depth);
      for(let j=0;j<77;j++){
        const y0=bend(j),y1=bend(j+1),expand=arc*j*.07;
        c.drawImage(front,0,238+j,940,1,-expand,y0,940+2*expand,y1-y0+.5);
      }
      rect(0,0,940,77*depth,rgb(62,33,13,.17*arc))
    }
    line(0,0,940,0,'#75462153',1.3)
  })
}
function apparatus(){
  // Rear body, viewfinder, strap, dials and quick-release plate.
  const steel=grad(44,422,'#617287','#18202e','#090f1b','#141825','#040815');
  const side=across(665,600,'#0b1522','#425266','#080f18','#1a252f');
  for(let x of [800,965,1140]){
    line(960,443,x,790,'#020814',28);line(953,443,x-7,790,'#3a4451',4)
  }
  rect(899,437,119,57,steel,9);rect(876,437,160,22,ink,6);
  rect(939,474,52,41,'#131c27',6);
  shadow(18,8,10,'#030816bb',()=>{
    rect(634,81,624,373,steel,27);rect(759,53,151,60,'#111824',12)
  });
  rect(634,80,624,367,side,24);
  rect(638,84,616,360,grad(84,360,'#46505a','#191e28','#0a101b'),22);
  rect(647,90,596,344,'#161d29',16);
  rect(664,62,79,22,'#101727',5);rect(668,62,72,5,'#54606a');
  rect(776,35,132,65,'#10151f',13);rect(780,39,124,56,steel,11);
  rect(794,45,96,44,'#030b17',9);rect(808,52,68,28,'#162635',5);
  glow(826,58,28,'#509dac',.32);
  rect(1098,55,100,30,'#131a25',5);
  for(let x=1103;x<1197;x+=5)rect(x,60,1.6,19,'#67747f');
  rect(646,93,542,340,'#060a0e',11);
  for(let y of [133,186,362,400]){
    dot(1218,y,16,'#010712');dot(1218,y-1,14,'#353e4a');dot(1218,y+1,13,'#181e28')
  }
  dot(1218,266,32,'#0b1019');dot(1218,266,30,'#485263');dot(1218,266,27,'#181f29');
  dot(1218,266,15,'#080d17');dot(1218,266,13,'#3f4750');
  for(let j=0;j<4;j++)local(1218,266,j*pi*.5,1,()=>path([-3,-20,3,-20,0,-24],'#9ca4ab'));
  path([1214,127,1224,133,1214,139],'#b9c9cc');
  for(let j=0;j<3;j++)rect(1211,181+5*j,14,1.5,'#adb8bc');
  for(let x of [946,965,984,1003,1022])dot(x,92,2,'#050812')
}
function stands(){
  rect(0,0,W,H,grad(0,H,'#0a1325','#293752','#18213b','#090f1c','#050917'));
  glow(240,250,475,'#774063',.51);glow(1112,185,345,'#15516f',.3);
  for(let [x,y,r] of [[66,38,11],[133,59,19],[523,37,24],[1088,11,7],[576,92,9]]){
    dot(x,y,r,'#ffc79c2c');glow(x,y,r*2,'#ffb988',.34)
  }
  rect(0,452,650,22,grad(452,22,'#6b8197','#273850','#0b0e1c'));
  for(let j=0;j<9;j++)rect(j*80,473,12,260,'#0b101b');
  for(let j=0;j<20;j++){
    const x=j*32,y=23+41*sin(j*.162);
    line(x-34,23+41*sin((j-1)*.162),x,y,'#dbb88a8a',1);
    path([x-30,y-5,x-4,y,x-18,y+22],['#3799a080','#e7907380','#e2c89880'][j%3])
  }
  apparatus()
}
function phone(photo,msg,f){
  local(640,351,0,1,()=>{
    shadow(39,12,24,'#1b101acd',()=>rect(-311,-566,622,1150,'#071522',65));
    rect(-309,-562,618,1140,across(-309,618,'#cab799','#68625b','#302630','#ffeaca','#554a40'),65);
    rect(-303,-556,606,1128,'#071320',63);rect(-288,-541,576,1100,'#e3e0d7',55);
    rect(-287,-430,574,950,grad(-430,950,'#b5cccb','#e3ded2'));
    group(()=>{clip(-258,-294,516,323,18);c.drawImage(photo,-258,-294,516,323)});
    if(f>=1605){
      shadow(10,0,4,'#16233128',()=>rect(-258,56,366,93,'#fffcf2',20));
      path([-253,74,-273,74,-253,97],'#fffcf2');label(msg,-76,103,43,'#202535')
    }
    rect(-288,-530,576,1030,gradient(c.createLinearGradient(-250,-260,140,40),
      ['#fffbdb30','#fffff100','#ffffff00']))
  })
}
