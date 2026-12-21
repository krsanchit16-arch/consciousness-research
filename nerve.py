#!/usr/bin/env python3
"""Nerve: the research corpus as a bundled citation map.

Every message is a leaf, grouped field -> agent -> message. Every citation is a filament
routed through that hierarchy (Holten's hierarchical edge bundling), so work inside one
field stays near the rim and cross-field work braids through the core. The trunk you see
IS the interdisciplinary traffic; a siloed panel would render as a bare ring.

    python3 nerve.py            # writes nerve.html (standalone, no network)
    python3 nerve.py out.html
"""
import json, math, sys
from pathlib import Path

from audit import corpus, fields

ROOT = Path(__file__).parent
A_FRAC, B_FRAC = 0.30, 0.425     # rim ellipse: width is 0.30 of height, so it reads as a nerve
R_FIELD, R_AGENT = 0.34, 0.66    # where the hierarchy's inner hubs sit, as a fraction of the rim
PAD = 0.22                       # blank angle between fields, in units of one leaf slot
N_LABELS = 16


def hierarchy(msgs, fld):
    """field -> agent -> messages by time. The tree the filaments are routed through."""
    tree = {}
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        f = fld.get(m["from"]) or ("seed" if m["from"] == "human" else "other")
        tree.setdefault(f, {}).setdefault(m["from"], []).append(m["id"])
    return dict(sorted(tree.items(), key=lambda kv: -sum(len(v) for v in kv[1].values())))


def layout(tree):
    """Angles for every node. Leaves share the rim; each group's hub sits at its mean angle."""
    slots = sum(len(v) for ags in tree.values() for v in ags.values()) + PAD * len(tree)
    step = 2 * math.pi / slots
    pos, cursor = {}, 0.0
    for f, agents in tree.items():
        f0 = cursor
        for a, ids in agents.items():
            a0 = cursor
            for n, i in enumerate(ids):
                pos[i] = (cursor * step, 1.0 + 0.055 * math.sin(n * 2.4) - 0.02 * (n % 3))
                cursor += 1
            pos[f"agent:{a}"] = ((a0 + cursor) / 2 * step, R_AGENT)
        pos[f"field:{f}"] = ((f0 + cursor) / 2 * step, R_FIELD)
        cursor += PAD
    pos["root"] = (0.0, 0.0)
    return pos


def nerve_data():
    claims, msgs, cites, load = corpus()
    fld = fields()
    tree = hierarchy(msgs, fld)
    pos = layout(tree)
    parent, flist = {}, list(tree)
    for f, agents in tree.items():
        parent[f"field:{f}"] = "root"
        for a, ids in agents.items():
            parent[f"agent:{a}"] = f"field:{f}"
            for i in ids:
                parent[i] = f"agent:{a}"

    def chain(i):                       # leaf -> root
        out, cur = [i], i
        while cur in parent:
            cur = parent[cur]
            out.append(cur)
        return out

    def route(u, v):                    # up to the lowest common ancestor and back down
        cu, cv = chain(u), chain(v)
        shared = set(cu) & set(cv)
        up = [n for n in cu if n not in shared or n == next(n2 for n2 in cu if n2 in shared)]
        down = [n for n in cv if n not in shared or n == next(n2 for n2 in cv if n2 in shared)]
        return up + down[::-1][1:]

    idx = {i: n for n, i in enumerate(pos)}
    nodes = []
    for i, (ang, rad) in pos.items():
        m = msgs.get(i)
        c = claims.get(i)
        nodes.append({
            "a": round(ang, 4), "r": round(rad, 3),
            "k": m["kind"][:4] if m else ("root" if i == "root" else i.split(":")[0]),
            "w": load.get(i, 0),
            # same precedence as bus.ledger: refuted > contested > proved > supported > proposed
            "s": (0 if not c else 4 if c["refuted"] else 2 if c["open_ch"] else 3 if c["proof"]
                  else 1 if len(c["sup"]) >= 2 else 0),
            "f": flist.index(fld.get(m["from"], "seed" if m and m["from"] == "human" else "other"))
                 if m and (fld.get(m["from"]) or m["from"] == "human") in flist else -1,
            "by": m["from"] if m else "", "id": i if m else "",
            "t": (m["text"][:260] if m else i.replace("field:", "").replace("agent:", "")),
        })
    edges = [[idx[u], idx[v], [idx[n] for n in route(u, v)]]
             for u, vs in cites.items() for v in vs if u in idx and v in idx]
    taken = []
    for w, k in sorted(((n["w"], k) for k, n in enumerate(nodes) if n["w"] > 0), reverse=True):
        a = nodes[k]["a"]
        if len(taken) >= N_LABELS:
            break
        if all(abs((a - b + math.pi) % (2 * math.pi) - math.pi) > 0.14 for b in taken):
            taken.append(a)
            nodes[k]["L"] = (nodes[k]["by"] + " " + nodes[k]["t"][:30]).upper()

    stats = {"msgs": len(msgs), "edges": len(edges), "claims": len(claims),
             "contested": sum(1 for c in claims.values() if c["open_ch"] and not c["refuted"]),
             "supported": sum(1 for c in claims.values()
                              if not c["open_ch"] and not c["proof"] and len(c["sup"]) >= 2),
             "proved": sum(1 for c in claims.values() if c["proof"] and not c["open_ch"]),
             "refuted": sum(1 for c in claims.values() if c["refuted"]),
             "fields": len([f for f in flist if f not in ("seed", "other")]),
             "cross": round(100 * sum(1 for u, v, _ in edges
                                      if nodes[u]["f"] != nodes[v]["f"] and nodes[u]["f"] >= 0
                                      and nodes[v]["f"] >= 0) / max(1, len(edges)))}
    return {"nodes": nodes, "edges": edges, "stats": stats,
            "fields": [f for f in flist], "A": A_FRAC, "B": B_FRAC}


def page():
    """The standalone nerve page. dashboard.py serves this at /nerve.html too."""
    return HTML.replace("__DATA__", json.dumps(nerve_data(), separators=(",", ":")))


def build(out):
    Path(out).write_text(page())
    print(f"{out}  {Path(out).stat().st_size // 1024} KB")


HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Nerve — research corpus citation map</title>
<style>
 html,body{margin:0;height:100%;background:#05030a;color:#cdbfe3;
   font:11px/1.5 ui-monospace,"SF Mono",Menlo,monospace;overflow:hidden}
 canvas{display:block;position:absolute;inset:0}
 .pane{position:absolute;pointer-events:none;letter-spacing:.09em}
 #head{top:26px;left:30px;max-width:46ch}
 #head h1{font:600 15px/1.3 inherit;margin:0 0 6px;color:#f0e6ff;letter-spacing:.14em}
 #head p{margin:0;color:#8a7aa6}
 #foot{bottom:24px;left:30px;color:#6f6189}
 #foot b{color:#d9a7ff;font-weight:600}
 #key{bottom:24px;right:30px;text-align:right;color:#6f6189}
 #key i{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:6px;
   vertical-align:1px;font-style:normal}
 #tip{position:absolute;display:none;max-width:40ch;padding:9px 11px;background:#140a1fee;
   border:1px solid #4a2d6b;border-radius:7px;color:#e5d8f5;pointer-events:none;
   box-shadow:0 8px 34px #000a;letter-spacing:.02em;z-index:5}
 #tip b{color:#ff9ae8}#tip s{display:block;color:#8a7aa6;text-decoration:none;margin-top:4px}
 /* ?embed=1: inside the dashboard panel the page's own chrome is redundant and
    collides with the rim labels, so only the canvas and the tooltip remain. */
 body.embed{background:transparent}
 body.embed #head,body.embed #foot,body.embed #key{display:none}
</style></head><body>
<script>if(new URLSearchParams(location.search).has("embed"))document.body.classList.add("embed")</script>
<canvas id="c"></canvas>
<div class="pane" id="head"><h1>CONSCIOUSNESS RESEARCH — CITATION NERVE</h1>
 <p id="sub"></p></div>
<div class="pane" id="foot"></div>
<div class="pane" id="key">
 <div><i style="background:#c77dff"></i>claim or note</div>
 <div><i style="background:#7ae7ff"></i>supported (2+ fields)</div>
 <div><i style="background:#6ef2b0"></i>proved (Lean, kernel-checked)</div>
 <div><i style="background:#ffb24d"></i>contested (open challenge)</div>
 <div><i style="background:#ff5d6c"></i>refuted (proved false)</div>
 <div style="margin-top:6px;opacity:.7">node size = how much rests on it</div></div>
<div id="tip"></div>
<script>
const D = __DATA__, N = D.nodes, E = D.edges;
const cv = document.getElementById('c'), g = cv.getContext('2d');
let W, H, cx, cy, A, B, dpr;
function fit(){
  dpr = Math.min(2, devicePixelRatio||1);
  W = innerWidth; H = innerHeight;
  cv.width = W*dpr; cv.height = H*dpr; cv.style.width = W+'px'; cv.style.height = H+'px';
  g.setTransform(dpr,0,0,dpr,0,0);
  cx = W/2; cy = H/2 + 6; B = H*D.B; A = Math.min(B*D.A, W*0.30);
  place(); paths();
}
// polar -> screen, on a tall narrow ellipse so the bundle reads as a nerve, not a wheel
function place(){ for(const n of N){ n.x = cx + A*n.r*Math.sin(n.a); n.y = cy - B*n.r*Math.cos(n.a); } }

// Holten bundling: pull each filament onto its route through the hierarchy, then relax
// it back toward the straight line. beta<1 keeps a little independence so fibres separate.
const BETA = 0.93;
function paths(){
  for(const e of E){
    const r = e[2], p = [], n0 = N[e[0]], n1 = N[e[1]], L = r.length;
    for(let i=0;i<L;i++){
      const n = N[r[i]], t = i/(L-1);
      const sx = n0.x + t*(n1.x-n0.x), sy = n0.y + t*(n1.y-n0.y);
      let x = BETA*n.x + (1-BETA)*sx, y = BETA*n.y + (1-BETA)*sy;
      if(i>0 && i<L-1){ const j = ((e[0]*31+e[1]*17+i*7)%100)/100-0.5; x += j*13; y += j*11; }
      p.push(x,y);
    }
    e[3] = p;
  }
}
function curve(p){                      // Catmull-Rom through the control points
  g.moveTo(p[0],p[1]);
  for(let i=0;i<p.length-2;i+=2){
    const x0=p[Math.max(0,i-2)],y0=p[Math.max(0,i-1)],x1=p[i],y1=p[i+1],
          x2=p[i+2],y2=p[i+3],x3=p[Math.min(p.length-2,i+4)],y3=p[Math.min(p.length-1,i+5)];
    g.bezierCurveTo(x1+(x2-x0)/6, y1+(y2-y0)/6, x2-(x3-x1)/6, y2-(y3-y1)/6, x2, y2);
  }
}
const HOT = e => N[e[0]].k==='chal' || N[e[1]].k==='chal';
let hover = -1, tick = 0;
const pulses = Array.from({length:26},()=>({e:(Math.random()*E.length)|0, u:Math.random()}));

function draw(){
  g.setTransform(dpr,0,0,dpr,0,0);
  g.globalCompositeOperation = 'source-over';
  g.fillStyle = '#05030a'; g.fillRect(0,0,W,H);
  g.globalCompositeOperation = 'lighter';
  const breathe = 0.86 + 0.14*Math.sin(tick/95);

  for(const pass of [[6.5,0.032],[2.4,0.070],[0.9,0.150]]){   // wide haze -> bright core
    g.lineCap='round';
    for(const heavy of [0,1]){                    // trunks carrying load drawn heavier than twigs
      const k = heavy ? 1.7 : 1;
      g.lineWidth = pass[0]*k;
      g.strokeStyle = `rgba(206,86,255,${pass[1]*breathe*(heavy?1.15:1)})`;
      g.beginPath();
      for(const e of E) if(!HOT(e) && (+(N[e[0]].w>=5||N[e[1]].w>=5))===heavy) curve(e[3]);
      g.stroke();
      g.strokeStyle = `rgba(255,150,70,${pass[1]*0.95*breathe})`;
      g.beginPath();
      for(const e of E) if(HOT(e) && (+(N[e[0]].w>=5||N[e[1]].w>=5))===heavy) curve(e[3]);
      g.stroke();
    }
  }
  if(hover>=0){                                   // light up one message's whole dependency
    g.lineWidth = 1.4; g.strokeStyle = 'rgba(255,225,255,.62)';
    g.beginPath(); for(const e of E) if(e[0]===hover||e[1]===hover) curve(e[3]); g.stroke();
  }
  for(const p of pulses){                         // signals running the fibres
    const pt = E[p.e][3], L = pt.length/2 - 1, f = p.u*L, i = Math.min(L-1, f|0), t = f-i;
    const x = pt[i*2]+(pt[i*2+2]-pt[i*2])*t, y = pt[i*2+1]+(pt[i*2+3]-pt[i*2+1])*t;
    const gr = g.createRadialGradient(x,y,0,x,y,9);
    gr.addColorStop(0,'rgba(255,240,255,.85)'); gr.addColorStop(1,'rgba(200,120,255,0)');
    g.fillStyle = gr; g.beginPath(); g.arc(x,y,9,0,7); g.fill();
    p.u += 0.0032; if(p.u>=1){ p.u = 0; p.e = (Math.random()*E.length)|0; }
  }
  for(const n of N){                              // nodes: size = load, colour = status
    if(n.r < 0.9 || (!n.w && n.s===0)) continue;   // unloaded leaves would just draw a hard rim
    const big = Math.min(7, 1.3 + Math.sqrt(n.w)*0.85);
    const col = n.s===4 ? '255,93,108' : n.s===3 ? '110,242,176' :
                n.s===2 ? '255,178,77' : n.s===1 ? '122,231,255' : '199,125,255';
    const gr = g.createRadialGradient(n.x,n.y,0,n.x,n.y,big*3.2);
    gr.addColorStop(0,`rgba(${col},.95)`); gr.addColorStop(1,`rgba(${col},0)`);
    g.fillStyle = gr; g.beginPath(); g.arc(n.x,n.y,big*3.2,0,7); g.fill();
  }
  g.globalCompositeOperation = 'source-over';     // labels read as type, not as light
  g.font = '9px ui-monospace,Menlo,monospace'; g.textBaseline = 'middle';
  const lab = N.filter(n => n.L);
  for(const side of [1,-1]){                      // stack-free: nudge each label clear of the last
    const col = lab.filter(n => (Math.sin(n.a)>=0?1:-1)===side).sort((p,q)=>p.y-q.y);
    let last = -1e9;
    for(const n of col){ n.ly = Math.max(n.y, last + 13); last = n.ly; }
  }
  for(const n of N){
    if(!n.L) continue;
    const right = Math.sin(n.a) >= 0, ex = cx + (right?1:-1)*(A + 34), ey = n.ly;
    g.strokeStyle = 'rgba(190,140,230,.40)'; g.lineWidth = 1;
    g.beginPath(); g.moveTo(n.x,n.y); g.lineTo(ex-(right?6:-6),ey); g.stroke();
    g.fillStyle = n.s===2 ? '#ffc98a' : n.s===1 ? '#a9efff' : '#d9bcf5';
    g.textAlign = right?'left':'right'; g.fillText(n.L, ex+(right?4:-4), ey);
  }
  tick++; requestAnimationFrame(draw);
}
addEventListener('mousemove', ev => {
  let best = -1, bd = 220;
  for(let i=0;i<N.length;i++){ const n=N[i]; if(n.r<1) continue;
    const d=(n.x-ev.clientX)**2+(n.y-ev.clientY)**2; if(d<bd){bd=d;best=i;} }
  hover = best;
  const tip = document.getElementById('tip');
  if(best<0){ tip.style.display='none'; return; }
  const n = N[best];
  tip.innerHTML = `<b>${n.id}</b> · ${n.by} · ${n.k}` +
    (n.w?` · ${n.w} claims rest on it`:'') + `<s>${n.t.replace(/[<>]/g,'')}</s>`;
  tip.style.display='block';
  tip.style.left = Math.min(W-320, ev.clientX+16)+'px';
  tip.style.top  = Math.min(H-120, ev.clientY+16)+'px';
});
const s = D.stats;
document.getElementById('sub').textContent =
  `${s.msgs} messages · ${s.edges} citations · ${s.fields} fields · each filament is one citation, routed through field and author`;
document.getElementById('foot').innerHTML =
  `<b>${s.claims}</b> claims &nbsp; <b>${s.supported}</b> supported &nbsp; <b>${s.proved}</b> proved &nbsp; <b>${s.contested}</b> contested ` +
  `&nbsp; <b>${s.cross}%</b> of citations cross a field boundary`;
addEventListener('resize', fit); fit(); draw();
</script></body></html>"""


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else ROOT / "nerve.html")
