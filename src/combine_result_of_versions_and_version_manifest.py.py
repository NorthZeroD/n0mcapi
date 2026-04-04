import json
from version_manifest import VersionManifestV2, VersionV2, Latest


def combine(
    result_of_versions_json: dict, version_manifest_v2_json: VersionManifestV2
) -> dict:
    result: dict = {}
    versions: list[VersionV2] = version_manifest_v2_json["versions"]
    latest: Latest = version_manifest_v2_json["latest"]

    result["latest_release"] = latest["release"]
    result["latest_snapshot"] = latest["snapshot"]
    result["latest_version"] = latest["snapshot"]
    for v in versions:
        result[v["id"]] = {
            "id": v["id"],
            "type": v["type"],
            "url": v["url"],
            "time": v["time"],
            "release_time": v["releaseTime"],
            "sha1": v["sha1"],
            "compliance_level": v["complianceLevel"],
        }
        if v["id"] in result_of_versions_json:
            result[v["id"]] |= result_of_versions_json[v["id"]]
        else:
            result[v["id"]]["world_version"] = -1
            result[v["id"]]["protocol_version"] = -1
            result[v["id"]]["resource_major"] = -1
            result[v["id"]]["resource_minor"] = -1
            result[v["id"]]["data_major"] = -1
            result[v["id"]]["data_minor"] = -1

    return result


if __name__ == "__main__":
    with open("result_of_versions.json", "rt") as f:
        result_of_versions_json = json.loads(f.read())
    with open("version_manifest_v2.json", "rt") as f:
        version_manifest_v2_json = json.loads(f.read())
    result = combine(result_of_versions_json, version_manifest_v2_json)

    len_result_of_version_json = len(result_of_versions_json)
    len_manifest_versions = len(version_manifest_v2_json['versions'])
    len_result = len(result)
    print(f"len_result_of_version_json = {len_result_of_version_json}")
    print(f"len_manifest_versions = {len_manifest_versions}")
    print(f"len_result = {len_result}")
    print(
        f"(len_result == len_manifest_versions + 3) = {len_result == len_manifest_versions + 3}"
    )

    with open("n0mcapi.json", "wt") as f:
        f.write(json.dumps(result, indent=2))
