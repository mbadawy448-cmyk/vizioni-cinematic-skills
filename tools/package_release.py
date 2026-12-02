"""Create portable standalone skill archives; no network or model calls."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

def main():
    version = (ROOT / "release/version.txt").read_text().strip()
    assert re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", version)
    DIST.mkdir(exist_ok=True)
    archives = []
    for skill in sorted((ROOT / "skills").iterdir()):
        if not (skill / "SKILL.md").is_file():
            continue
        archive = DIST / f"{skill.name}-{version}.zip"
        with ZipFile(archive, "w", ZIP_DEFLATED) as z:
            for path in sorted(skill.rglob("*")):
                if not path.is_file():
                    continue
                assert not path.is_symlink()
                rel = path.relative_to(skill)
                assert not any(part.startswith(".") or part == "__pycache__" for part in rel.parts)
                info = ZipInfo(str(Path(skill.name) / rel).replace("\\", "/"), (2020,1,1,0,0,0))
                info.compress_type = ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                z.writestr(info, path.read_bytes())
        with ZipFile(archive) as z:
            assert z.testzip() is None
            assert {name.split("/")[0] for name in z.namelist()} == {skill.name}
            assert f"{skill.name}/SKILL.md" in z.namelist()
        archives.append(archive)
    assert len(archives) == 6
    (DIST / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in archives), encoding="utf-8")
    print(f"Packaged {len(archives)} skills for {version}")

if __name__ == "__main__":
    main()
