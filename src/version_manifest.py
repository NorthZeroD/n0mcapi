from typing import TypedDict


class Latest(TypedDict):
    release: str
    snapshot: str


class Version(TypedDict):
    id: str
    type: str
    url: str
    time: str
    releaseTime: str


class VersionManifest(TypedDict):
    latest: Latest
    versions: list[Version]
