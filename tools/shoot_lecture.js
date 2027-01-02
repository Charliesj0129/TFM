// 拍一段講演影片。node shoot_lecture.js 分鏡.json 起 迄 輸出.mp4 聲音.wav fps
const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const pw = require(process.env.PLAYWRIGHT || 'playwright');
const [src, a, z, out, wav, fps] = process.argv.slice(2), FPS = +fps || 20;
(async () => {
  const film = JSON.parse(fs.readFileSync(src)), only = process.env.STILLS;
  const b = await pw.chromium.launch({ args: ['--force-color-profile=srgb'] });
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on('pageerror', (e) => { console.error('畫面錯誤', e.message); process.exit(1); });
  await p.goto('file://' + path.resolve(__dirname, '../engine/lecture/film.html'));
  await p.evaluate((d) => load(d), film);
  await p.evaluate(async () => { await Promise.all([...document.fonts].map((f) => f.load().catch(() => 0))); await document.fonts.ready; });
  const cdp = await p.context().newCDPSession(p);
  const shot = async () => Buffer.from((await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 93, optimizeForSpeed: true })).data, 'base64');
  const B = film.beats, total = film.total;
  if (only) { // 只拍幾句的最後一格，用來檢查
    const want = new Set(only.split(',').map(Number));
    for (let i = +a; i < +z; i++) {
      await p.evaluate((i) => enter(i), i);
      if (want.has(i)) { await p.evaluate(([t, c, n]) => at(t, c, n), [B[i].dur, B[i].t, total]); fs.writeFileSync(path.join(out, `s${String(i).padStart(4, '0')}.jpg`), await shot()); }
    }
    await b.close(); return;
  }
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'animation', '-crf', '24', '-g', String(FPS * 10), '-pix_fmt', 'yuv420p', '-threads', '1', '-c:a', 'aac', '-b:a', '80k', '-movflags', '+faststart', '-shortest', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const push = (f) => new Promise((r) => (ff.stdin.write(f) ? r() : ff.stdin.once('drain', r)));
  const t0 = B[+a].t; let n = 0, shots = 0;
  for (let i = +a; i < +z; i++) {
    const s = await p.evaluate((i) => { enter(i); return span(i); }, i), end = Math.round((B[i].t + B[i].dur - t0) * FPS), st = B[i].t - t0;
    while (n < end) {
      const t = n / FPS - st;
      await p.evaluate(([t, c, N]) => at(t, c, N), [Math.max(0, t), B[i].t + t, total]);
      const f = await shot(); shots++;
      if (t >= s) { while (n < end) { await push(f); n++; } } else { await push(f); n++; }
    }
    if (i % 25 === 0) console.log(i, (n / FPS).toFixed(0) + 's', shots);
  }
  ff.stdin.end(); await new Promise((r) => ff.on('close', r)); await b.close(); console.log('完成', out, n / FPS);
})();
