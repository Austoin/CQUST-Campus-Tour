"""Measure fore-aft ankle drift only during flat-foot phases of straight, steady-speed game captures."""
from pathlib import Path
from collections import defaultdict
import csv
root=Path(__file__).resolve().parents[1]
trace=list(csv.DictReader((root/'展示/动作/trace.csv').open()))
lines=[]
for clip,first,end,stride,period,flat in [('Walk',110,251,1.30,60/60,(.105,.38)),('Run',276,403,3.00,36/60,(.05,.128))]:
    steps=defaultdict(list)
    for f in trace[first:end+1]:
        assert f['clip']==clip
        time=float(f['t'])/period
        for side,phase in [('l',time),('r',(time+.5)%1)]:
            if flat[0]<=phase<=flat[1]:
                key=(side,round(float(f[side+'_x'])/stride))
                x=float(f[side+'_x'])
                steps[key].append(x)
    # Each foot is stationary at a different world location for each step.
    groups=[v for v in steps.values() if len(v)>=(3 if clip=="Walk" else 2)]
    assert len(groups)>=4, (clip,steps)
    max_drift=max((max(g)-min(g))*1000 for g in groups)
    speed=abs(float(trace[first]['px'])-float(trace[end]['px']))*60/(end-first)
    lines.append(f"{clip}   steps={len(groups)}  phase={flat[0]}..{flat[1]}   speed={speed:.5f} m/s   max fore-aft range={max_drift:.3f} mm")
    assert abs(speed-stride/period)<.005 and max_drift<3
(root/'展示/foot_contact.txt').write_text('\n'.join(lines),'utf8')
print(*lines,sep='\n')
