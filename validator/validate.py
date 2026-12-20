#!/usr/bin/env python3
"""VAP žinučių validatorius. Naudojimas: python3 validator/validate.py failas.json [...]"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sdk", "python"))
from vap import validate

if __name__ == "__main__":
    bad = 0
    for path in sys.argv[1:]:
        errs = validate(json.load(open(path)))
        print(path, "OK" if not errs else "KLAIDOS: " + "; ".join(errs))
        bad += bool(errs)
    sys.exit(1 if bad else 0)
