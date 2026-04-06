import json
from pathlib import Path


def extract_data_from_version_id_json(
    version_id_json_str: str, version_id: str
) -> dict:
    j: dict = json.loads(version_id_json_str)

    asset_index: dict = j["assetIndex"]
    downloads: dict = j["downloads"]
    client: dict = downloads["client"]
    server: dict = downloads.get("server", {})
    windows_server: dict = downloads.get("windows_server", {})

    server_exist: int
    s: dict = {}
    if server == {} and windows_server == {}:
        server_exist = 0
    elif server != {} and windows_server == {}:
        server_exist = 1
        s = {
            "server_jar_url": server["url"],
            "server_jar_sha1": server["sha1"],
            "server_jar_size": server["size"],
        }
    elif server == {} and windows_server != {}:
        server_exist = 2
        s = {
            "windows_server_exe_url": windows_server["url"],
            "windows_server_exe_sha1": windows_server["sha1"],
            "windows_server_exe_size": windows_server["size"],
        }
    elif server != {} and windows_server != {}:
        server_exist = 3
        s = {
            "server_jar_url": server["url"],
            "server_jar_sha1": server["sha1"],
            "server_jar_size": server["size"],
            "windows_server_exe_url": windows_server["url"],
            "windows_server_exe_sha1": windows_server["sha1"],
            "windows_server_exe_size": windows_server["size"],
        }

    result: dict = {}
    result = {
        # "version_id": version_id,
        # "version_type": j["type"],
        # "release_time": j["releaseTime"],
        "asset_index_json_url": asset_index["url"],
        "asset_index_json_sha1": asset_index["sha1"],
        "asset_index_json_size": asset_index["size"],
        "asset_index_id": asset_index["id"],
        "asset_total_size": asset_index["totalSize"],
        "client_jar_url": client["url"],
        "client_jar_sha1": client["sha1"],
        "client_jar_size": client["size"],
        "server_exist": server_exist,
    }
    result |= s

    return result


def main(the_versions_dir: Path) -> dict:
    result: dict = {}
    for subdir in the_versions_dir.iterdir():
        version_id = str(subdir.name)
        if subdir.is_dir():
            version_json_path = subdir / f"{version_id}.json"
            with open(version_json_path, "rt") as f:
                s = f.read()
                try:
                    r = extract_data_from_version_id_json(s, version_id)
                    result[version_id] = r
                except KeyError as e:
                    print(f"[{version_id}]\t{e}")
    return result


if __name__ == "__main__":
    cwd = Path.cwd()
    r = main(cwd / "versions")
    s = json.dumps(r, indent=2)
    with open("result_of_version_id_json.json", "wt") as f:
        f.write(s)
