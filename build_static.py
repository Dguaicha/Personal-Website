"""Render the portfolio to static files for Cloudflare Workers Assets."""

from pathlib import Path
import shutil

from app import app


ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "dist"
STATIC_DIR = ROOT / "static"


def main():
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)

    OUTPUT_DIR.mkdir(parents=True)
    with app.test_client() as client:
        response = client.get("/")
        if response.status_code != 200:
            raise RuntimeError(f"Portfolio render failed with HTTP {response.status_code}")
        (OUTPUT_DIR / "index.html").write_bytes(response.data)

    static_output_dir = OUTPUT_DIR / "static"
    static_output_dir.mkdir()
    shutil.copytree(STATIC_DIR / "css", static_output_dir / "css")
    shutil.copytree(
        STATIC_DIR / "assets",
        static_output_dir / "assets",
        ignore=shutil.ignore_patterns("README.md"),
    )
    print(f"Built static portfolio in {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
