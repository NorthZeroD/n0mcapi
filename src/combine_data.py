import json, sys
from pathlib import Path


def merge(dict1, dict2) -> dict:
    for key, value in dict2.items():
        if isinstance(value, dict) and key in dict1 and isinstance(dict1[key], dict):
            dict1[key] = merge(dict1[key], value)
        else:
            dict1[key] = value
    return dict1


def combine(the_results_dir: Path, api_version: int) -> dict:
    with open(the_results_dir / "result_of_version_manifest_v2_json.json", "rt") as f:
        vmj: dict = json.loads(f.read())
    with open(the_results_dir / "result_of_version_id_json.json", "rt") as f:
        vij: dict = json.loads(f.read())
    with open(the_results_dir / "result_of_version_json.json", "rt") as f:
        vj: dict = json.loads(f.read())

    r = merge(vmj.copy(), vij)
    rr = merge(r.copy(), vj)
    result = {"api_version": api_version} | rr
    return result


if __name__ == "__main__":
    argv = sys.argv
    argc = len(argv)
    idt = None if argc == 2 and argv[1] == "release" else 2
    cwd = Path.cwd()
    api_version = 100
    r = combine(cwd, api_version)
    s = json.dumps(r, indent=idt)
    with open("n0mcapi.json", "wt") as f:
        f.write(s)
