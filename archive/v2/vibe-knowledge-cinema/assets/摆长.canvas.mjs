export function setup({canvas, width, height}) {
  const c = canvas.getContext('2d');
  c.scale(width / 1280, height / 720);
  return f => {
    c.fillStyle = '#0c1928';
    c.fillRect(0,0,1280,720);
    c.lineWidth = 3;
    c.strokeStyle = '#94b5c2';
    c.beginPath(); c.moveTo(180,150); c.lineTo(1100,150); c.stroke();
    for (const [x,period,color] of [[380,1,'#f7c17c'], [880,2,'#7dc9d3']]) {
      const a = .22 * Math.cos(2*Math.PI*f/(period*30));
      const length = 96 * period ** 2;
      const tx = x+length*Math.sin(a), ty = 150+length*Math.cos(a);
      c.beginPath(); c.moveTo(x,150); c.lineTo(tx,ty); c.stroke();
      for (const [cx,cy,r,tint] of [[x,150,7,'#94b5c2'], [tx,ty,21,color]]) {
        c.fillStyle = tint;
        c.beginPath(); c.arc(cx,cy,r,0,Math.PI*2); c.fill();
      }
    }
  };
}
