import json
from version_manifest_format import VersionManifestV2, VersionV2, Latest
from pathlib import Path


def extract_data_from_version_manifest_v2_json(
    version_manifest_v2_json_str: str,
) -> dict:
    j: VersionManifestV2 = json.loads(version_manifest_v2_json_str)

    versions: list[VersionV2] = j["versions"]
    latest: Latest = j["latest"]

    result: dict = {}
    result["latest_version"] = latest["snapshot"]
    result["latest_release"] = latest["release"]
    result["latest_snapshot"] = latest["snapshot"]
    for v in versions:
        result[v["id"]] = {
            "version_id": v["id"],
            "version_type": v["type"],
            "release_time": v["releaseTime"],
            "compliance_level": v["complianceLevel"],
            "version_id_json_url": v["url"],
            "version_id_json_sha1": v["sha1"],
        }

    return result


def main(version_manifest_v2_json_path: Path) -> dict:
    with open(version_manifest_v2_json_path, "rt") as f:
        version_manifest_v2_json = f.read()
    return extract_data_from_version_manifest_v2_json(version_manifest_v2_json)


if __name__ == "__main__":
    cwd = Path.cwd()
    r = main(cwd / "version_manifest_v2.json")
    s = json.dumps(r, indent=2)
    with open("result_of_version_manifest_v2_json.json", "wt") as f:
        f.write(s)
