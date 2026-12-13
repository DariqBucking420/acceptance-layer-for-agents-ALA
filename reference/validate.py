#!/usr/bin/env python3
"""Minimal ALA conformance checker (zero dependencies).

Usage: python3 reference/validate.py reference/examples/work-order.json
Checks structural invariants every ALA implementation shares. A starting
point, not the conformance verifier (SPEC §5).
"""
import json, sys, re

def fail(msg):
    print("FAIL: " + msg); sys.exit(1)

def check_work_order(o):
    for k in ("work_order_id","issuer","worker_ref","task_package","stop_line_policy","conflict_domain"):
        if k not in o: fail("work order missing '%s'" % k)
    if not re.match(r"^[a-z0-9_-]+$", o["work_order_id"]): fail("work_order_id shape")
    tp=o["task_package"]
    for k in ("order","blueprints","acceptance_criteria"):
        if k not in tp: fail("task_package missing '%s'" % k)
    if not isinstance(tp["acceptance_criteria"], list) or not tp["acceptance_criteria"]:
        fail("acceptance_criteria must be non-empty list")
    for c in tp["acceptance_criteria"]:
        for k in ("id","reading","target"):
            if k not in c: fail("criterion missing '%s'" % k)
    if o["stop_line_policy"] not in ("on_criteria_met","on_unreachable","on_stop_condition"):
        fail("stop_line_policy enum")
    if "status" in o and o["status"] not in ("draft","signed","queued","active","green","hold","audited","delivered","failed","retired"):
        fail("status enum (canonical tokens per SPEC §3.5)")

def check_report(o):
    for k in ("order_ref","readings","produced_at","signature"):
        if k not in o: fail("report missing '%s'" % k)
    if not str(o["signature"]).startswith("sha16:"): fail("signature must be sha16-prefixed")

def check_gates(arr):
    if not isinstance(arr, list) or not arr: fail("gate readings must be non-empty list")
    for g in arr:
        for k in ("gate_id","decision","rationale"):
            if k not in g: fail("gate missing '%s'" % k)
        if g["decision"] not in ("PASS","FAIL","UNKNOWN"): fail("decision enum")

def main():
    if len(sys.argv)!=2:
        print(__doc__); sys.exit(2)
    o=json.load(open(sys.argv[1],encoding="utf-8"))
    if isinstance(o,list): check_gates(o)
    elif "task_package" in o: check_work_order(o)
    elif "readings" in o: check_report(o)
    else: fail("unrecognized document kind")
    print("PASS: "+sys.argv[1])

if __name__=="__main__":
    main()
