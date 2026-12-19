// Record the live dashboard while the agents run.
// 1) a real-time tour (tour.webm), 2) a frame every 20 s until every agent has exited (frames/).
// Then: demo/make-video.sh assembles demo.mp4.  Run: [OUT=dir] node demo/record.js [url]
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const DIR = process.env.OUT || __dirname, LOGS = path.join(__dirname, '..', 'logs');
const url = process.argv[2] || 'http://127.0.0.1:8800/';
const sleep = ms => new Promise(r => setTimeout(r, ms));
// fund.pid: the merit-funding loop; agents are all down for a minute between rounds
const anyAlive = () => fs.readdirSync(LOGS).filter(f => f.endsWith('.pid')).some(f => {
  try { process.kill(+fs.readFileSync(path.join(LOGS, f), 'utf8'), 0); return true; } catch { return false; }
});
const size = {width: 1600, height: 1000};
(async () => {
  const b = await chromium.launch();
  if (!fs.existsSync(path.join(DIR, 'tour.webm'))) {  // tour once; a restart only adds frames
  const ctx = await b.newContext({viewport: size, recordVideo: {dir: DIR, size}});
  const p = await ctx.newPage();
  await p.goto(url); await sleep(4000);
  const click = sel => p.locator(sel).first().dispatchEvent('click');
  // tour: field, one agent's live reasoning, crosswalk, agent cards, back to the field
  await sleep(40000);
  await p.locator('#net .node').nth(1).dispatchEvent('click'); await sleep(25000);
  await p.locator('#net .node').nth(5).dispatchEvent('click'); await sleep(20000);
  await click('[data-v=crosswalk]'); await sleep(20000);
  await click('[data-v=agents]'); await sleep(15000);
  await click('[data-v=network]'); await sleep(40000);
  const v = p.video(); await ctx.close(); fs.renameSync(await v.path(), path.join(DIR, 'tour.webm'));
  }
  // time-lapse
  const fdir = path.join(DIR, 'frames'); fs.mkdirSync(fdir, {recursive: true});
  const p2 = await b.newPage({viewport: size}); await p2.goto(url); await sleep(4000);
  let i = fs.readdirSync(fdir).length;
  while (true) {
    await p2.screenshot({path: path.join(fdir, String(i++).padStart(5, '0') + '.png')});
    if (i % 3 === 0) await p2.locator('#net .node').nth((i / 3) % 8).dispatchEvent('click').catch(() => {});
    if (!anyAlive() || fs.existsSync(path.join(DIR, 'STOP'))) break;
    await sleep(20000);
  }
  await b.close();
  console.log(`tour.webm + ${i} frames`);
})();
