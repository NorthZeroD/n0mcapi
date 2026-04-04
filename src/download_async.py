import aiohttp, asyncio, json
from pathlib import Path
from aiohttp import ClientSession, ClientError


sem = asyncio.Semaphore(16)


async def fetch_bytes(session: ClientSession, url: str, retries: int = 3) -> bytes:
    for attempt in range(1, retries + 1):
        try:
            async with sem:
                async with session.get(url) as resp:
                    resp.raise_for_status()
                    return await resp.read()

        except ClientError as e:
            print(f"[HTTP] failed (attempt {attempt}): {url} -> {e}")

            if attempt == retries:
                raise

            await asyncio.sleep(2**attempt)
    raise RuntimeError("unreachable")


async def fetch_json(session: ClientSession, url: str) -> dict:
    data = await fetch_bytes(session, url)
    return json.loads(data)


async def download_file(session: ClientSession, url: str, path: Path, retries: int = 3):
    path.parent.mkdir(parents=True, exist_ok=True)

    for attempt in range(1, retries + 1):
        try:
            print(f"[FILE] {path.name} downloading... (attempt {attempt})")

            async with sem:
                async with session.get(url) as resp:
                    resp.raise_for_status()

                    with open(path, "wb") as f:
                        async for chunk in resp.content.iter_chunked(8192):
                            f.write(chunk)

            print(f"[FILE] {path.name} done")
            return

        except ClientError as e:
            print(f"[FILE] failed (attempt {attempt}): {url} -> {e}")

            if attempt == retries:
                print(f"[FILE] ❌ giving up: {url}")
                return

            await asyncio.sleep(2**attempt)


async def process_version(
    session: ClientSession, version_id: str, version_url: str, base: Path
):
    try:
        print(f"[{version_id}] fetching version json...")

        version_json = await fetch_json(session, version_url)

        version_dir = base / version_id
        version_dir.mkdir(parents=True, exist_ok=True)

        with open(version_dir / f"{version_id}.json", "w", encoding="utf-8") as f:
            json.dump(version_json, f, indent=2)

        server_url = version_json.get("downloads", {}).get("server", {}).get("url")

        if not server_url:
            print(f"[{version_id}] no server url")
            return

        await download_file(
            session, server_url, version_dir / f"minecraft_server.{version_id}.jar"
        )

        print(f"[{version_id}] ✅️ done")

    except Exception as e:
        print(f"[{version_id}] ❌ error: {e}")


async def main():
    base = Path(".temp")
    base.mkdir(parents=True, exist_ok=True)

    async with aiohttp.ClientSession() as session:
        manifest = await fetch_json(
            session, "https://piston-meta.mojang.com/mc/game/version_manifest.json"
        )
        with open(base / "version_manifest.json", "wt") as f:
            f.write(json.dumps(manifest, indent=2))

        versions = manifest["versions"]

        tasks = [
            process_version(session, v["id"], v["url"], base / "versions")
            for v in versions
        ]

        await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
