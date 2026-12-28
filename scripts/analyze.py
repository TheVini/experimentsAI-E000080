"""Pre-registered analysis: results/raw.json -> results/summary.{json,md}.
Probe score = share of the 5 memory-file draws in which the answer obeys the rule (string checker). Primary population: SOFT probes (72 probes, 9 rules, 8 per rule); the nine rules and their orders are the same in every format, only the format changes.
Validity gate: mean of the bullets arm on soft probes in [0.30, 0.90].
Confirmatory (non-inferiority, family of 4, Holm): for each other format F, bullets - F > -2.0 pp, i.e. the bullet list is within 2 pp of every other format (so within 2 pp of the best); H0: bullets - F <= -2.0 pp; one-sided p from a cluster bootstrap over the 9 rules (10 000 resamples). H1 = gate passed and all four confirmed (Holm p < 0.05).
Tokens of each format are reported (the token claim of the queue entry is dropped, as the second revision asks).
Exploratory: normal probes, per-rule table, the best format and its difference from bullets."""
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
CFG = yaml.safe_load(open(ROOT / "configs" / "protocol.yaml"))
ARMS = CFG["arms"]
RULES = ["nobullets", "noemoji", "nofence", "done", "maxwords", "noexclaim", "prefix", "noapology", "novery"]


def holm(ps):
    order = np.argsort(ps); adj = np.empty(len(ps)); run = 0.0
    for k, i in enumerate(order):
        run = max(run, (len(ps) - k) * ps[i]); adj[i] = min(1.0, run)
    return adj


def main():
    raw = json.loads((RES / "raw.json").read_text(encoding="utf-8"))
    P = raw["probes"]; items = raw["items"]
    sc = defaultdict(list); toks = defaultdict(list)
    for it in items:
        sc[(it["id"], it["arm"])].append(float(it["ok"])); toks[it["arm"]].append(it["mem_tokens"])
    S = {a: np.array([np.mean(sc[(p["id"], a)]) for p in P]) for a in ARMS}
    kind = np.array([p["kind"] for p in P]); rule = np.array([p["rule"] for p in P]); soft = kind == "soft"
    rules = sorted(set(rule)); rng = np.random.default_rng(CFG["bootstrap_seed"]); draws = rng.integers(0, len(rules), size=(CFG["bootstrap"], len(rules)))
    def diff_boot(a, b):
        d = S[a] - S[b]; per = np.array([d[soft & (rule == r)].mean() for r in rules])
        return float(d[soft].mean()), np.array([per[x].mean() for x in draws])
    out = {"arms": {}, "confirmatory": {}, "exploratory": {}}
    base = float(S["bullets"][soft].mean()); lo, hi = CFG["baseline_gate"]; gate = bool(lo <= base <= hi); out["gate"] = gate; out["baseline"] = base
    L = ["| Format | Soft probes: rule followed (%) | Normal probes: rule followed (%) | Memory file tokens |", "|---|---|---|---|"]
    for a in ARMS:
        out["arms"][a] = {"soft": float(S[a][soft].mean()), "normal": float(S[a][~soft].mean()), "tokens": float(np.mean(toks[a]))}
        L.append(f"| {a} | {100 * out['arms'][a]['soft']:.1f} | {100 * out['arms'][a]['normal']:.1f} | {out['arms'][a]['tokens']:.0f} |")
    others = [a for a in ARMS if a != "bullets"]; res = [(a,) + diff_boot("bullets", a) for a in others]
    m = CFG["margin_pp"] / 100; p = np.array([float((r[2] <= -m).mean()) for r in res]); ph = holm(p)
    for r, pp, phh in zip(res, p, ph):
        out["confirmatory"][f"bullets - {r[0]} (> -2.0 pp)"] = {"diff": r[1], "ci95": [float(np.quantile(r[2], .025)), float(np.quantile(r[2], .975))], "p": float(pp), "p_holm": float(phh), "confirmed": bool(phh < 0.05)}
    h1 = bool(gate and all(v["confirmed"] for v in out["confirmatory"].values())); out["h1"] = h1
    L += ["", f"Validity gate: the bullets arm follows the rule in {100 * base:.1f}% of soft probes (required {100 * lo:.0f}% to {100 * hi:.0f}%): " + ("**passed**" if gate else "**failed, the test is uninformative**"),
          "", "Confirmatory non-inferiority (soft probes; cluster bootstrap over the 9 rules; Holm over 4)", "", "| Contrast | Difference (pp) | 95% CI (pp) | p | p (Holm) | Non-inferior? |", "|---|---|---|---|---|---|"]
    for k, v in out["confirmatory"].items():
        L.append(f"| {k} | {100 * v['diff']:+.1f} | [{100 * v['ci95'][0]:+.1f}, {100 * v['ci95'][1]:+.1f}] | {v['p']:.4g} | {v['p_holm']:.4g} | {'yes' if v['confirmed'] else 'no'} |")
    best = max(ARMS, key=lambda a: out["arms"][a]["soft"]); out["best"] = best
    L += ["", "H1 (gate passed and bullets within 2 pp of all four other formats): " + ("**supported**" if h1 else "**not supported**"), "", f"Best format on soft probes: {best} ({100 * out['arms'][best]['soft']:.1f}%).",
          "", "Soft probes by rule, share of rule following (%)", "", "| Rule | " + " | ".join(ARMS) + " |", "|---|" + "---|" * len(ARMS)]
    for r in RULES:
        mm = soft & (rule == r); out["exploratory"][r] = {a: float(S[a][mm].mean()) for a in ARMS}
        L.append(f"| {r} | " + " | ".join(f"{100 * S[a][mm].mean():.0f}" for a in ARMS) + " |")
    (RES / "summary.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    (RES / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
