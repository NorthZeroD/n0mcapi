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


class VersionV2(TypedDict):
    id: str
    type: str
    url: str
    time: str
    releaseTime: str
    sha1: str
    complianceLevel: int


class VersionManifestV2(TypedDict):
    latest: Latest
    versions: list[VersionV2]
