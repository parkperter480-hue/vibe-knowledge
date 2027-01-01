// FRAME_SUBTITLES and SFX indices come from the approved storyboard at build time.
export async function setup({canvas,width,height,THREE}){
  c=canvas.getContext('2d',{willReadFrequently:true,alpha:false});
  const board=FRAME_SUBTITLES;
  const caption=n=>board.find(row=>row[0]===n)[3];
  const field=layer(1440,900,school),rails=tracks(THREE,field);
  const finished=layer(1440,900,()=>rails.photo(840));
  const live=layer(1440,900,()=>{}),accum=layer(1440,900,()=>{});
  const paper=layer(940,315,()=>stationery('',false));
  const signed=layer(940,315,()=>stationery(caption(14),true));
  const night=layer(1600,1000,()=>desk(false)),day=layer(1600,1000,()=>desk(true));
  const kit=layer(1280,720,stands);
  const fade=layer(1280,720,()=>rect(0,0,1280,720,grad(397,323,
    '#03071700',[.43,'#020716a3'],[.73,'#050917da'],'#020717df')));
  const cosmos=layer(1280,720,()=>{
    rect(0,0,W,H,grad(0,H,'#050a1c','#101b34','#040b1c'));
    glow(640,360,681,'#184063',.33);
    const r=seeded(2027);
    for(let j=0;j<410;j++)dot(r()*1280,r()*718,r()*1.45,rgb(163,222,248,.52*r()))
  });
  function props(morning=false){
    c.drawImage(morning?day:night,-152,-112);
    pencil();petal(101,99,1,.59);petal(148,126,.66,1);petal(234,666,1.05,-.8);
    petal(1139,431,.87,.8);petal(1032,632,1.18,-.7);
    petal(319,42,1.14,-.35);petal(103,469,.64,1)
  }
  function tabletop(f){
    const a=ease(1290,1395,f),opening=f<150;
    const scale=opening?mix(1,1.62,ease(40,156,f)):mix(1.3,1,a);
    local(640,324,0,scale,()=>{
      c.translate(-640,-324);props();
      group(()=>{
        if(opening&&f<46)c.filter='blur('+Math.round((1-ease(9,46,f))*5)+'px)';
        printPhoto(finished,mix(640,331,a),mix(324,514,a),mix(875,520,a),mix(-.077,-.16,a))
      });
      fold(paper,signed,f);
      add(()=>glow(1017,15,402,'#ffbb7d',.09))
    })
  }
  function comparison(f){
    const t=ease(150,225,f);
    const s=mix(2.62,1,t),px=mix(640,320,t),py=mix(324,262,t);
    local(px,py,0,s,()=>{
      c.translate(-320,-262);
      c.drawImage(kit,0,0);
      for(let i of [0,1]){
        const x=i?657:60,y=99;
        const v=i?accum:live,save=c;c=v.getContext('2d');
        rails.photo(f,!i);c=save;
        group(()=>{clip(x,y,520,325,i?6:1);c.drawImage(v,x,y,520,325)});
      }
      if(f>=240&&f<840){
        add(()=>glow(1218,322,19,'#ff4e24',.62));dot(1218,322,4,'#ff9472');
        // A single uninterrupted sweep along the bezel lasts exactly one exposure.
        const tip=657+(f-240)/600*520;
        for(let j=0;j<=20;j++)rect(657+j*26,432,1.4,j%5?4:7,'#8094a394');
        rect(657,428,520,2,'#40505e');rect(657,428,tip-657,2.4,'#ffd190');
        add(()=>glow(tip,429,11,'#ffaf5e',.6))
      }
    })
  }
  function graph(f){
    c.drawImage(cosmos,0,0);
    if(f<870){
      const k=ease(840,870,f);
      alpha(1-k,()=>comparison(840));
      const w=mix(520,1200,k),x=mix(917,640,k),y=mix(261.5,312,k);
      c.drawImage(finished,x-w/2,y-w*.3125,w,w*.625);return
    }
    rails.space(f)
  }
  function end(f){
    props(true);
    local(616,110,-.028,.87,()=>{c.translate(-591,-238);c.drawImage(paper,0,0)});
    printPhoto(finished,406,340,604,-.12);
    const a=1-(1-sat((f-1695)/15))**2;
    printPhoto(finished,mix(1615,850,a),mix(290,371,a),623,mix(.19,.085,a))
  }
  function subtitles(f){
    const row=board.find(([,a,b])=>f>=a&&f<b);if(!row)return;
    const [num,,,txt]=row;
    if([12,14,16].includes(num))return;
    const lines=txt.split('/'),hi={4:['蓝色',cyan],6:['长曝光',ivory],7:['橘色',gold],10:['4秒',cyan],11:['16秒',gold]}[num];
    alpha(num===17?.86:1,()=>c.drawImage(fade,0,0));
    for(let [n,text] of lines.entries()){
      const y=(num===17?641:580)+58*(n-(lines.length-1)/2);
      const size=num===17?52:46;
      const runs=hi?text.split(new RegExp('('+hi[0]+')')):[text];
      c.font='600 '+size+'px "Microsoft YaHei", sans-serif';
      const lengths=runs.map(word=>c.measureText(word).width);
      let x=(1280-lengths.reduce((a,b)=>a+b,0))/2;
      shadow(8,0,3,'#020411e8',()=>{
        for(let [j,t] of runs.entries()){
          label(t,x+lengths[j]/2,y,size,j===1?hi[1]:'#fffaf0','Microsoft YaHei',j===1?700:600);
          x+=lengths[j]
        }
      })
    }
  }
  return function draw(f){
    c.save();c.scale(width/1280,height/720);c.imageSmoothingQuality='high';
    rect(0,0,W,H,'#080e1d');
    if(f<150)tabletop(f);
    else if(f<840)comparison(f);
    else if(f<1290)graph(f);
    else if(f<1500)tabletop(f);
    else if(f<1695){props(true);phone(finished,caption(16),f)}
    else end(f);
    shade();subtitles(f);c.restore()
  }
}
