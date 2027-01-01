// Reusable Three.js point sprites. Positions are in world units, diameters in 720p pixels.
export function seeded(seed) {
  let x = seed >>> 0;
  return () => {
    x = (Math.imul(x, 1664525) + 1013904223) >>> 0;
    return x / 4294967296;
  };
}

export function glowPoints(T, points, height) {
  const g = new T.BufferGeometry();
  const colors = [], sizes = [], alpha = [];
  for (const p of points) {
    colors.push(...new T.Color(p.color).toArray());
    sizes.push(p.size);
    alpha.push(p.alpha ?? 1);
  }
  const xyz = new T.Float32BufferAttribute(points.flatMap(p => p.xyz), 3);
  g.setAttribute('position', xyz);
  g.setAttribute('tint', new T.Float32BufferAttribute(colors, 3));
  g.setAttribute('diameter', new T.Float32BufferAttribute(sizes, 1));
  g.setAttribute('strength', new T.Float32BufferAttribute(alpha, 1));
  const mat = new T.ShaderMaterial({
    transparent:true, depthWrite:false, depthTest:true, blending:T.AdditiveBlending,
    uniforms:{scale:{value:height/720}, gain:{value:1}},
    vertexShader: [
      'attribute vec3 tint; attribute float diameter, strength;',
      'uniform float scale; varying vec3 rgb; varying float opacity;',
      'void main(){',
      '  gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.);',
      '  gl_PointSize = diameter*scale; rgb=tint; opacity=strength;',
      '}'
    ].join('\n'),
    fragmentShader: [
      'varying vec3 rgb; varying float opacity; uniform float gain;',
      'void main(){',
      '  vec2 d=2.*gl_PointCoord-1.; float r=dot(d,d);',
      '  float light=0.8*exp(-24.*r)+0.2*exp(-5.*r);',
      '  gl_FragColor=vec4(rgb,opacity*gain*light);',
      '  #include <colorspace_fragment>',
      '}'
    ].join('\n')
  });
  const cloud = new T.Points(g,mat);
  cloud.frustumCulled = false;
  return cloud;
}

// Sample a trajectory by absolute frame. No history buffer, safe for seeking and chunking.
export function trail(T, {height, count=64, duration=12, color=0xffbd6a, size=18}) {
  const cloud = glowPoints(T,Array.from({length:count},(_,i)=>{
    const k = 1-i/count;
    return {xyz:[0,0,0], color, size:size*(.22+.78*k), alpha:k*k*.65};
  }),height);
  const pos = cloud.geometry.attributes.position;
  function update(f, pointAt) {
    for (let i=0; i<count; i++) {
      const p=pointAt(f-duration*i/Math.max(1,count-1));
      pos.setXYZ(i,p.x,p.y,p.z);
    }
    pos.needsUpdate=true;
  }
  return {cloud,update};
}
