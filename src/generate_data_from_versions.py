import json
from pathlib import Path


def parse_version_json(version_json_str: str) -> dict:
    j: dict = json.loads(version_json_str)
    r: dict = {}
    r["world_version"] = j.get("world_version", -1)
    r["protocol_version"] = j.get("protocol_version", -1)

    jpv = j["pack_version"]
    if isinstance(jpv, int):
        j["pack_version"] = {"resource": jpv, "data": jpv}
    pv: dict = j["pack_version"]

    r["resource_major"] = pv.get("resource_major", -1)
    r["resource_minor"] = pv.get("resource_minor", -1)
    r["data_major"] = pv.get("data_major", -1)
    r["data_minor"] = pv.get("data_minor", -1)

    if r["resource_major"] == -1:
        r["resource_major"] = j["pack_version"]["resource"]
    if r["data_major"] == -1:
        r["data_major"] = j["pack_version"]["data"]

    return r


def gen(the_versions_dir: Path) -> dict:
    result: dict = {}
    for subdir in the_versions_dir.iterdir():
        if subdir.is_dir():
            version_json_path = subdir / "version.json"
            try:
                with open(version_json_path, "rt") as f:
                    s = f.read()
                    version_id = str(subdir.name)
                    r = parse_version_json(s)
                    result[version_id] = r
                    # print(f"OK:\t{version_json_path}")
            except FileNotFoundError:
                # print(f"NOT_FOUND:\t{version_json_path}")
                pass
    return result


if __name__ == "__main__":
    cwd = Path.cwd()
    r = gen(cwd)
    s = json.dumps(r, indent=2)
    with open("result_of_versions.json", "wt") as f:
        f.write(s)
