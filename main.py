import os

LINE = (
    "BTC closes tomorrow, Dec 9, at $49,850: the Fed's 2 p.m. ET rate decision "
    "delivers a dovish cut that re-rates the relief rally off Saturday's "
    "$40,833 flush; the call dies on any hourly close below $46,067, "
    "yesterday's low."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
