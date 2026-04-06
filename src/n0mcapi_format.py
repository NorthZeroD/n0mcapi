from typing import TypedDict

class VersionN0(TypedDict):
    index_old_to_new: int
    version_id: str
    version_type: str
    release_time: str
    compliance_level: int
    version_id_json_url: str
    version_id_json_sha1: str
    asset_index_json_url: str
    asset_index_json_sha1: str
    asset_index_json_size: int
    asset_index_id: str
    asset_total_size: int
    client_jar_url: str
    client_jar_sha1: str
    client_jar_size: int
    # 0 no server
    # 1 jar only
    # 2 exe only
    # 3 jar and exe
    server_exist: int
    server_jar_url: str
    server_jar_sha1: str
    server_jar_size: int
    windows_server_exe_url: str
    windows_server_exe_sha1: str
    windows_server_exe_size: int
    world_version: int
    protocol_version: int
    # 0 unavailable
    # 1 resource_major and data_major only, and they are same
    # 2 resource_major and data_major only
    # 3 all available
    pack_version_format: int
    resource_major: int
    resource_minor: int
    data_major: int
    data_minor: int

class ContentN0(TypedDict):
    api_version: int
    latest_version: str
    latest_release: str
    latest_snapshot: str
    number_of_versions: int
    version: VersionN0
    # versions...
