// The camera, projection and props are the same as in V1.1.
// From the answer onward, match the cropped phone and then lift away from the desk.
export async function setup(options){
  const base = await originalSetup(options);
  const {THREE, width, height} = options;
  const field = layer(1440,900,school);
  const lights = tracks(THREE,field);
  const print = layer(1440,900,()=>lights.photo(840));
  const wood = layer(1600,1000,()=>desk(true));
  const programme = layer(940,315,()=>stationery('',false));
  const fade = layer(1280,720,()=>rect(0,0,W,H,grad(420,300,
    '#03071700',[.5,'#070f23b0'],'#020617fb')));
  function answer(text){
    shadow(11,1,4,'#13202c35',()=>rect(688,526,210,92,'#9bebe5',20));
    path([894,545,914,545,894,568],'#9bebe5');
    label(text,794,573,45,'#112b38')
  }
  function photoPair(f){
    const settle=1-(1-sat((f-1695)/15))**2;
    const lift=ease(1710,1923,f);
    const dusk=ease(1765,1905,f);
    const scale=1-.165*lift;
    local(640,352-31*lift,0,scale,()=>{
      c.translate(-640,-352);
      c.drawImage(wood,-152,-112);
      pencil();
      for(let q of [[101,99,1,.59],[148,126,.66,1],[234,666,1.05,-.8],
                    [1139,431,.87,.8],[1032,632,1.18,-.7],[319,42,1.14,-.35],[103,469,.64,1]])
        petal(...q);
      local(616,110,-.028,.87,()=>c.drawImage(programme,-591,-238));
      printPhoto(print,406,340,604,-.12);
      printPhoto(print,mix(1615,850,settle),mix(290,371,settle),623,mix(.19,.085,settle));
      // Last sunlight crossing the prints. Both intersections stay registered on paper.
      alpha(dusk,()=>{
        rect(-165,-140,1640,1060,'#07133191');
        add(()=>{
          const x=mix(1730,230,dusk);
          glow(x,230,780,'#ffab56',.21);
          for(const [u,v] of [[406,340],[850,371]]){
            glow(u,v,66,'#ffe4aa',.39);glow(u,v,84,'#ffca80',.23,.055)
          }
        })
      })
    });
    shade();
    c.drawImage(fade,0,0)
  }
  return f=>{
    if(f<1695)base(f);
    if(f<1656)return;
    const row=ENDING.find(([id,a,b])=>f>=a && f<b);
    group(()=>{
      c.scale(width/1280,height/720);
      if(f<1695){answer(row[3]);return}
      photoPair(f);
      if(row){
        const [id,a,b,text]=row;
        const amount=ease(a-1,a+5,f)*(1-ease(b-(id===20?12:5),b,f));
        alpha(amount,()=>shadow(9,0,3,'#020411f0',()=>{
          label(text,640,619,id===19?45:51,ivory)
        }))
      }
      // Leave the last six frames fully black, without a title or an audio sting.
      alpha(ease(1908,1944,f),()=>rect(0,0,1280,720,'#000000'))
    })
  }
}
