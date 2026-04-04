import requests, json
from requests import Response
from pathlib import Path
from version_manifest_format import VersionManifest, Version


def download(url: str, path: str, base: str = ".temp") -> Response:
    the_path = Path(base) / path
    the_path.parent.mkdir(parents=True, exist_ok=True)
    res = requests.get(url)
    res.raise_for_status()
    with open(the_path, "wt") as f:
        f.write(json.dumps(json.loads(res.text), indent=2))
    return res


def download_version_manifest_json() -> tuple[int, VersionManifest]:
    res = download(
        "https://piston-meta.mojang.com/mc/game/version_manifest.json",
        "version_manifest.json",
    )
    j: VersionManifest = json.loads(res.text)
    cnt = len(j["versions"])
    return cnt, j


def download_version_manifest_v2_json() -> tuple[int, VersionManifest]:
    res = download(
        "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json",
        "version_manifest_v2.json",
    )
    j: VersionManifest = json.loads(res.text)
    cnt = len(j["versions"])
    return cnt, j


def download_version_json(
    version_manifest_json: VersionManifest, version_index_from_end: int
) -> dict:
    versions: list[Version] = version_manifest_json["versions"]
    target_version: Version = versions[-(version_index_from_end + 1)]
    id: str = target_version["id"]
    url: str = target_version["url"]
    res = download(url, f"{id}.json")
    return json.loads(res.text)


if __name__ == "__main__":
    download_version_manifest_json()
    download_version_manifest_v2_json()
