#!/usr/bin/env python3
"""Read-only Genesis documentation/fixture sanity checker. Does not compile or run Blood."""
from pathlib import Path
import json, re, hashlib, sys
ROOT=Path(__file__).resolve().parents[1]
def load(path): return json.loads((ROOT/path).read_text(encoding="utf-8"))
def check(condition, reason):
    if not condition: raise AssertionError(reason)
def identifier(v): return isinstance(v,str) and re.fullmatch(r"[A-Za-z0-9_-]{1,64}",v) is not None
def bounded(v): return type(v) in (int,float) and 0 <= v <= 1000000 and v == int(v)
def spec_oracle(x):
    keys={"id","expected_qty","proposed_qty","revision","current_revision","approved","seen_ids"}
    if (type(x) is not dict or set(x)!=keys or not identifier(x["id"]) or
        not all(bounded(x[k]) for k in ("expected_qty","proposed_qty","revision","current_revision")) or
        type(x["approved"]) is not bool or type(x["seen_ids"]) is not list or
        not all(identifier(i) for i in x["seen_ids"]) or len(set(x["seen_ids"]))!=len(x["seen_ids"])):
        status="INVALID_INPUT"
    elif x["id"] in x["seen_ids"]: status="DUPLICATE"
    elif x["revision"]!=x["current_revision"]: status="STALE_REVISION"
    elif x["expected_qty"]!=x["proposed_qty"]: status="QUANTITY_MISMATCH"
    elif not x["approved"]: status="APPROVAL_REQUIRED"
    else: status="ELIGIBLE_SIMULATION"
    return {"status":status,"eligible":status=="ELIGIBLE_SIMULATION"}
def pair_oracle(x):
    pts=x["points"]; bounds=x["bounds"]; mode=x["mode"]
    if (mode not in ("carry","reset") or len(pts)>16 or
        any(type(p) is not list or len(p)!=2 or any(type(v) is not int or not -1000<=v<=1000 for v in p) for p in pts) or
        any(type(n) is not int or not 0<=n<=len(pts) for n in bounds) or bounds!=sorted(bounds)):
        return {"expected_error":"INVALID_INPUT"}
    k=0; out=[]
    for n in bounds:
        if mode=="reset": k=0
        pairs=[[i,j,(pts[i][0]-pts[j][0])**2+(pts[i][1]-pts[j][1])**2]
               for i in range(k,n) for j in range(i+1,n)]
        out.append({"pairs":pairs,"sum":sum(p[2] for p in pairs),"terminal_i":n})
        k=n
    return {"expected":out}
def validate(prepublish=False):
    # Allow the two generated receipts and inventory during prepublish stage.
    deferred={"verification/file-inventory.json","receipts/GENESIS-DOCUMENT-VALIDATION.json",
              "receipts/PUBLICATION-READBACK.json","receipts/GENESIS-CLOSURE.json"} if prepublish else set()
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.relative_to(ROOT).parts and "__pycache__" not in p.relative_to(ROOT).parts}
    required={"README.md","AGENTS.md","CHANGELOG.md","ROADMAP.md","BLACKBOX.json","UPSTREAM.md","CONTRIBUTING.md",
              "docs/ARCHITECTURE.md","docs/GOVERNANCE.md","docs/INTEGRATION-BOUNDARIES.md","docs/COMPETENCY-EVIDENCE.md",
              "research/sources.json","skills/registry.json","specifications/COMPUTATIONAL-CONTRACT.md","experiments/fixtures.json",
              "verification/ACCEPTANCE.md","receipts/receipt-schema.json","interventions/README.md","recovery/RECOVERY.md"}
    check(required<=files,"missing required file")
    registry=load("skills/registry.json")["skills"]
    check(len(registry)==15 and len({s["id"] for s in registry})==15 and len({s["path"] for s in registry})==15,"skill count or uniqueness")
    check({s["path"] for s in registry}=={p for p in files if p.startswith("skills/") and p.endswith("/SKILL.md")},"registry mismatch")
    sections=["Activation conditions","Required inputs","Execution procedure","Expected outputs","Failure conditions","Acceptance gates"]
    for s in registry:
        text=(ROOT/s["path"]).read_text(encoding="utf-8")
        check(text.startswith("---\nname: "+s["slug"]+"\n"),s["id"]+" frontmatter")
        check(all("## "+h in text for h in sections),s["id"]+" missing section")
        check(s["status"]=="specified_not_executed" and not any(s[k] for k in ("installed","execution_verified","reuse_verified","independent_acceptance")),s["id"]+" status")
    src=load("research/sources.json")
    check(len(src["sources"])==37 and len({e["id"] for e in src["sources"]})==37,"source register count")
    for e in src["sources"]:
        check(e["commit"]==src["commit"] and re.fullmatch(r"[a-f0-9]{40}",e["blob_sha"]) and
              e["url"]=="https://github.com/anomalyco/blood/blob/"+src["commit"]+"/"+e["path"] and bool(e["review_scope"]),"source identity")
    for path in files:
        if path.endswith(".json"): load(path)
    fixtures=load("experiments/fixtures.json")
    check(len(fixtures["transaction"])==19 and len(fixtures["pair_loops"])==8,"fixture count")
    for case in fixtures["transaction"]: check(spec_oracle(case["input"])==case["expected"],case["id"])
    for case in fixtures["pair_loops"]:
        result=pair_oracle(case["input"])
        check(all(case.get(k)==v for k,v in result.items()),case["id"])
    links=0
    for path in sorted(files):
        if not path.endswith(".md"): continue
        txt=(ROOT/path).read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)\n]+)\)",txt):
            dest=link.split("#",1)[0]
            if not dest or "://" in dest or dest.startswith("mailto:"): continue
            target=(ROOT/path).parent.joinpath(dest).resolve()
            check(target.is_relative_to(ROOT),"relative link outside root: "+path)
            rel=target.relative_to(ROOT).as_posix()
            check(target.exists() or rel in deferred,"missing relative link: "+path+" -> "+rel);links+=1
    box=load("BLACKBOX.json")
    check(box["experiments"]["compiler_runs"]==0 and box["experiments"]["benchmarks"]==0 and box["skills"]["qualified"]==0,"scope inflation")
    inv_path=ROOT/"verification/file-inventory.json"
    check(inv_path.exists() or prepublish,"missing inventory")
    if inv_path.exists():
        inv=load("verification/file-inventory.json")
        names=set(inv["expected_paths"])
        check(names<=files|deferred and files<=names,"inventory mismatch")
        for row in inv["sha256_entries"]:
            check(hashlib.sha256((ROOT/row["path"]).read_bytes()).hexdigest()==row["sha256"],"digest mismatch "+row["path"])
    return {"status":"PASS_DOCUMENTATION_ONLY","files_observed":len(files),"skill_specs":len(registry),
            "source_rows":len(src["sources"]),"fixture_oracle_sanity":{"transaction":len(fixtures["transaction"]),"pair_loops":len(fixtures["pair_loops"])},
            "relative_markdown_links_checked":links,"manifest_checked":inv_path.exists(),
            "compiler_runs":0,"benchmarks":0,"independent_acceptance":"pending"}
if __name__=="__main__":
    try:
        check(len(sys.argv)==1 or sys.argv[1:]==["--prepublish"], "usage: validate_genesis.py [--prepublish]")
        print(json.dumps(validate(prepublish="--prepublish" in sys.argv),indent=2))
    except Exception as exc: print("FAIL:",exc,file=sys.stderr); sys.exit(1)
