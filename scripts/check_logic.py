"""Check ideal switch connectivity in reconstructed SPICE netlists.
This is a static Boolean/topology check, not a transistor simulation.
"""
from pathlib import Path
from itertools import product
ROOT = Path(__file__).resolve().parents[1]

def load(name):
    return [line.lower().split()[:6] for line in (ROOT/'circuits'/name).read_text().splitlines() if line.lower().startswith('m') and not line.startswith('.')]

def solve(devices, inputs, output):
    graph = {}
    for _, drain, gate, source, bulk, model in devices:
        if gate not in inputs:
            raise ValueError(f'Unknown gate {gate}')
        if inputs[gate] == int(model == 'nm'):
            graph.setdefault(drain, set()).add(source)
            graph.setdefault(source, set()).add(drain)
    reached = {output}
    stack = [output]
    while stack:
        for n in graph.get(stack.pop(), set()) - reached:
            reached.add(n)
            stack.append(n)
    assert ('vdd' in reached) != ('0' in reached), (inputs, output, reached)
    return int('vdd' in reached)

inv = load('inverter.cir')
for x in (0, 1):
    assert solve(inv, {'in': x}, 'out') == 1-x

dev = load('compound_gate.cir')
assert len(dev) == 16
assert sum(m[-1] == 'nm' for m in dev) == 8
for values in product((0, 1), repeat=6):
    inputs = dict(zip('abcdef', values))
    inputs['d_bar'] = solve([m for m in dev if m[0] in ('m15','m16')], inputs, 'd_bar')
    inputs['y_bar'] = solve([m for m in dev if m[0] not in ('m13','m14','m15','m16')], inputs, 'y_bar')
    y = solve([m for m in dev if m[0] in ('m13','m14')], inputs, 'y')
    a,b,c,d,e,f = values
    expected = int(bool(e and ((a and b) or (c and not d) or f)))
    assert y == expected, (values, y, expected)
print('PASS: inverter (2/2) and compound gate (64/64) ideal-switch truth-table checks.')
