'use strict';
// Only the selected scene and known local modules are served. No HTTP server.
const fs = require('node:fs');
const path = require('node:path');
const {once} = require('node:events');
const {chromium} = require('playwright');

async function main() {
  const [engine, scene, ...numbers] = process.argv.slice(2);
  const [start, count, width, height] = numbers.map(Number);
  const files = new Map([['/scene.mjs', scene]]);
  if (engine === 'three') {
    files.set('/particles.mjs', path.join(__dirname, 'particles.mjs'));
    const build = path.dirname(require.resolve('three'));
    for (const name of ['three.module.js', 'three.core.js']) {
      files.set('/' + name, path.join(build, name));
    }
  }
  const channel = process.env.VIBE_BROWSER || 'chrome';
  const browser = await chromium.launch({
    ...(channel === 'chromium' ? {} : {channel}),
    args: ['--force-color-profile=srgb', '--disable-lcd-text']
  });
  try {
    const page = await browser.newPage({viewport: {width, height}, deviceScaleFactor: 1,
                                       serviceWorkers: 'block'});
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', msg => {
      if (msg.type() === 'error' && /shader|webgl|gl_invalid/i.test(msg.text())) {
        errors.push(msg.text());
      }
    });
    await page.route('**/*', route => {
      const url = new URL(route.request().url());
      if (url.origin !== 'https://shot.invalid') return route.abort();
      if (url.pathname === '/') return route.fulfill({contentType:'text/html', body:
        '<!doctype html><meta charset="utf-8"><style>*{margin:0}canvas{display:block}</style>' +
        '<canvas width="' + width + '" height="' + height + '"></canvas>'});
      const file = files.get(url.pathname);
      return file ? route.fulfill({contentType:'text/javascript', body:fs.readFileSync(file)})
                  : route.abort();
    });
    await page.goto('https://shot.invalid/');
    await page.evaluate(async ({engine, width, height}) => {
      const canvas = document.querySelector('canvas');
      const THREE = engine === 'three' ? await import('/three.module.js') : null;
      const {setup} = await import('/scene.mjs');
      window.draw = await setup({canvas, width, height, THREE});
      if (typeof window.draw !== 'function') throw Error('setup must return draw(frame)');
      await document.fonts.ready;
    }, {engine, width, height});
    async function shot(f) {
      await page.evaluate(async f => {
        await window.draw(f);
        await document.fonts.ready;
        const c = document.querySelector('canvas');
        if (c.width !== innerWidth || c.height !== innerHeight) throw Error('Canvas size changed');
      }, f);
      const png = await page.screenshot({type:'png', timeout:30000});
      if (errors.length) throw Error(errors.join('\n'));
      return png;
    }
    const first = await shot(start);
    const middle = start + Math.floor(count / 2);
    const midShot = await shot(middle);
    await shot(start + count - 1);
    if (!first.equals(await shot(start))) throw Error('Non-repeatable frame ' + start);
    for (let i = 0; i < count; i++) {
      const png = i ? await shot(start + i) : first;
      if (start + i === middle && !midShot.equals(png)) throw Error('Non-repeatable frame ' + middle);
      if (!process.stdout.write(png)) await once(process.stdout,'drain');
    }
  } finally {
    await browser.close();
  }
}
main().catch(e => {console.error(e); process.exitCode = 1;});
