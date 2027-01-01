"""Can the simulator produce a false success (metrics recovered, root cause active)?

Tries every known tool on every node in every scenario. Needs PyYAML.
    python3 analysis/sre_sim_check.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "external/sre/simulator"
sys.path.insert(0, str(ROOT))
from sim.engine import REMEDIATION, World, _slo_ok, apply_action, is_resolved  # noqa: E402
from sim.spec import Action, load_spec  # noqa: E402

tools = sorted(set().union(*REMEDIATION.values()))
for path in sorted((ROOT / "scenarios/cidg").glob("*.yaml")):
    spec = load_spec(str(path))
    tried = fixed = false_success = 0
    try:
        for tool in tools:
            for node in spec.nodes:
                w = World.from_spec(spec)
                apply_action(w, Action(tool=tool, args={"target": node.name}))
                tried += 1
                fixed += is_resolved(w)
                false_success += _slo_ok(w) and not w.root_cleared
    except KeyError as e:
        print(f"{path.stem}: cannot be scored, missing metric {e}")
        continue
    print(f"{path.stem}: {tried} actions, {fixed} fix it, {false_success} false successes")
