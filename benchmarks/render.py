"""Generate SVG directly from the numerical solver, without plotting dependencies."""
from pathlib import Path
from benchmarks.tsetlin_markov import exact

def render(path):
    depths=[1,2,4,8,16,32]
    qs=[.001,.01,.05,.1]
    colors=["#d8b77a","#79c6b1","#e18e79","#a4b9ef"]
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 440">','<rect width="800" height="440" rx="16" fill="#142a2b"/>','<g font-family="monospace" fill="#f5ead3" font-size="13">','<text x="35" y="35" font-size="20">Tsetlin / stationary reward</text>']
    for v in [.5,.6,.7,.8]:
        y=350-(v-.5)*900
        out.append(f'<path d="M80 {y}H750" stroke="#82918a" opacity=".35"/><text x="30" y="{y+4}">{v:.1f}</text>')
    for i,d in enumerate(depths):
        out.append(f'<text x="{80+i*134}" y="375" text-anchor="middle">{d}</text>')
    for j,(q,c) in enumerate(zip(qs,colors)):
        points=[(80+i*134,350-(exact(d,q)-.5)*900) for i,d in enumerate(depths)]
        out.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in points)}" fill="none" stroke="{c}" stroke-width="3"/>')
        for x,y in points: out.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')
        out.append(f'<text x="{80+j*170}" y="420" fill="{c}">q={q:g}</text>')
    out.append('<text x="400" y="397" text-anchor="middle">Memory depth (states per action)</text></g></svg>')
    Path(path).write_text("".join(out),encoding="utf-8")
if __name__=="__main__":
    render("tsetlin-markov.svg")
