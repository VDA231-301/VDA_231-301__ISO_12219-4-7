"""Validate a JSON document against the ISO 12219-4/-7 subschema and the generic VDA 231-301 schema.

Usage: python tools/validate.py <document.json>
Requires: pip install jsonschema referencing  (internet access to vda231-301.github.io)
"""
import json, sys, pathlib, urllib.request
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = pathlib.Path(__file__).resolve().parent.parent
SUB = ROOT / "VDA_231-301_ISO_12219-4-7_2013-04_2017-02.schema.json"
GENERIC = "https://vda231-301.github.io/schemas/generic/VDA_231-301_generic_v3.0.0.schema.json"

def main(path):
    sub = json.loads(SUB.read_text(encoding="utf-8"))
    with urllib.request.urlopen(GENERIC) as r:
        gen = json.loads(r.read().decode("utf-8"))
    reg = Registry().with_resources([(gen["$id"], Resource.from_contents(gen)),
                                     (sub["$id"], Resource.from_contents(sub))])
    doc = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    ok = True
    for name, schema in (("generic", gen), ("subschema", sub)):
        errors = list(Draft202012Validator(schema, registry=reg).iter_errors(doc))
        print(f"{name}: {'OK' if not errors else str(len(errors)) + ' error(s)'}")
        for e in errors[:10]:
            print("  -", "/".join(map(str, e.absolute_path)), ":", e.message[:200])
        ok &= not errors
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "VDA_231-301_ISO_12219-4-7_2013-04_2017-02.example.json"))
