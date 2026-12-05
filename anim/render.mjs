// Fast deterministic renderer: page must expose window.READY, window.DUR, window.render(t) on a <canvas id="c">.
// node render.mjs <page.html> <scene> <seconds|auto> <out.mp4> [fps=24] [w=1920] [h=1080]
// Grabs the canvas as JPEG (q 0.95) and pipes frames straight into ffmpeg (no PNG files) -> H.264 CRF 16.
import puppeteer from 'puppeteer-core';
import { spawn } from 'child_process';
import path from 'path';
const [,, page, scene, durArg, out, fps='24', w='1920', h='1080'] = process.argv;
const b = await puppeteer.launch({executablePath: process.env.CHROME || '/usr/bin/google-chrome', args:['--no-sandbox','--disable-gpu'], defaultViewport:{width:+w,height:+h}});
const p = await b.newPage(); const errs=[]; p.on('pageerror', e => errs.push(e.message));
await p.goto('file://' + path.resolve(page) + '?scene=' + encodeURIComponent(scene) + '&t=0');
await p.waitForFunction('window.READY===true', {timeout: 30000});
const dur = durArg === 'auto' ? await p.evaluate(() => window.DUR) : +durArg;
const n = Math.round(dur * +fps);
const ff = spawn('ffmpeg', ['-v','error','-y','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-r',fps,out], {stdio:['pipe','inherit','inherit']});
for (let i = 0; i < n; i++) {
  const b64 = await p.evaluate(t => { window.render(t); return document.getElementById('c').toDataURL('image/jpeg', 0.95).split(',')[1]; }, i / +fps);
  if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
}
ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
if (errs.length) { console.error('PAGE ERRORS:\n' + errs.join('\n')); process.exit(1); }
console.log(`rendered ${scene}: ${n} frames, ${dur}s -> ${out}`);
