import json
from pathlib import Path


def extract_data_from_version_json(version_json_str: str) -> dict:
    j: dict = json.loads(version_json_str)

    pack_version_format: int = -1
    p: dict = {}

    pvi = j["pack_version"]
    if isinstance(pvi, int):
        pack_version_format = 1
        p["resource_major"] = pvi
        p["data_major"] = pvi

    pvd = j["pack_version"]
    if isinstance(pvd, dict):
        resource = pvd.get("resource", -1)
        data = pvd.get("data", -1)

        resource_major = pvd.get("resource_major", -1)
        resource_minor = pvd.get("resource_minor", -1)
        data_major = pvd.get("data_major", -1)
        data_minor = pvd.get("data_minor", -1)

        if (
            resource == -1
            and data == -1
            and resource_major == -1
            and resource_minor == -1
            and data_major == -1
            and data_minor == -1
        ):
            raise KeyError("CANNOT FIND ANY KNOWN KEY")
        elif (
            resource != -1
            and data != -1
            and resource_major == -1
            and resource_minor == -1
            and data_major == -1
            and data_minor == -1
        ):
            pack_version_format = 2
            p["resource_major"] = resource
            p["data_major"] = data
        elif (
            resource == -1
            and data == -1
            and resource_major != -1
            and resource_minor != -1
            and data_major != -1
            and data_minor != -1
        ):
            pack_version_format = 3
            p["resource_major"] = resource_major
            p["resource_minor"] = resource_minor
            p["data_major"] = data_major
            p["data_minor"] = data_minor

    result: dict = {"pack_version_format": pack_version_format}
    result |= p
    return result


def main(the_versions_dir: Path) -> dict:
    result: dict = {}
    for subdir in the_versions_dir.iterdir():
        version_id = str(subdir.name)
        if subdir.is_dir():
            version_json_path = subdir / "version.json"
            try:
                with open(version_json_path, "rt") as f:
                    s = f.read()
                    r = extract_data_from_version_json(s)
                    result[version_id] = r
            except FileNotFoundError:
                result[version_id] = {"pack_version_format": 0}
                print(f"[{version_id}]\t'version.json' NOT FOUND")
    return result


if __name__ == "__main__":
    cwd = Path.cwd()
    r = main(cwd / "versions")
    s = json.dumps(r, indent=2)
    with open("result_of_version_json.json", "wt") as f:
        f.write(s)
