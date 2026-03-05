import argparse
from scraper.run import run

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True, help="Path to YAML config")
    args = p.parse_args()

    out = run(args.config)
    print(f"✅ Done. CSV saved to: {out}")