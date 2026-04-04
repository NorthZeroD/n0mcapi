#!/usr/bin/env bash

echo '
s/api_version/av/g
s/latest_version/lv/g
s/latest_release/lr/g
s/latest_snapshot/ls/g
s/version_type/vt/g
s/release_time/rt/g
s/compliance_level/cl/g
s/version_id_json_url/viju/g
s/version_id_json_sha1/vij1/g
s/version_id/vi/g
s/asset_index_id/aii/g
s/asset_index_json_url/aiju/g
s/asset_index_json_sha1/aij1/g
s/asset_index_json_size/aijs/g
s/asset_total_size/ats/g
s/client_jar_url/cju/g
s/client_jar_sha1/cj1/g
s/client_jar_size/cjs/g
s/server_exist/se/g
s/server_jar_url/sju/g
s/server_jar_sha1/sj1/g
s/server_jar_size/sjs/g
s/windows_server_exe_url/wseu/g
s/windows_server_exe_sha1/wse1/g
s/windows_server_exe_size/wses/g
s/world_version/wv/g
s/protocol_version/pv/g
s/pack_version_format/pvf/g
s/resource_major/rma/g
s/resource_minor/rmi/g
s/data_major/dma/g
s/data_minor/dmi/g
' > n0mcapi_obfus_map.sed

sed -f n0mcapi_obfus_map.sed n0mcapi.json > n0mcapi_obfus.json
