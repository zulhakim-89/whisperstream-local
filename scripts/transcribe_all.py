import argparse, json, os, sys, time, pathlib, subprocess
from datetime import datetime

def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return p.returncode, p.stdout

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input_dir", default="input")
    ap.add_argument("--output_dir", default="output")
    ap.add_argument("--model", default="small")
    ap.add_argument("--log", default="output/logs/run_{ts}.jsonl")
    args = ap.parse_args()

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_path = args.log.replace("{ts}", ts)
    pathlib.Path(os.path.dirname(log_path)).mkdir(parents=True, exist_ok=True)

    in_dir = pathlib.Path(args.input_dir)
    out_dir = pathlib.Path(args.output_dir)
    for sub in ["txt","srt","vtt","summaries","logs"]:
        (out_dir / sub).mkdir(parents=True, exist_ok=True)

    videos = sorted(in_dir.glob("*.mp4"))
    if not videos:
        print("No .mp4 in input/.")
        sys.exit(0)

    for vid in videos:
        t0 = time.time()
        cmd = [
            sys.executable, "-m", "whisper", str(vid),
            "--model", args.model, "--device", "cpu",
            "--output_dir", str(out_dir),
            "--output_format", "txt,srt,vtt",
            "--verbose", "False"
        ]
        code, out = run(cmd)
        rec = {
            "ts": datetime.now().isoformat(timespec="seconds"),
            "file": str(vid),
            "model": args.model,
            "engine": "whisper-cli",
            "code": code,
            "seconds": round(time.time()-t0, 2)
        }
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"[{rec['ts']}] {vid.stem} -> code={code} time={rec['seconds']}s")
    print(f"Log: {log_path}")

if __name__ == "__main__":
    main()
