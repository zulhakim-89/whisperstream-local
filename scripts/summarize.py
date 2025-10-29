import argparse, re, pathlib, math
from collections import Counter

def sentences(text): 
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]

def summarize(text, ratio=0.15, max_sentences=12, min_len=40):
    sents = sentences(text)
    if not sents: return ""
    words = re.findall(r"[A-Za-z0-9']+", text.lower())
    stop = set("the a an and or to of in on for with is are was were be been being this that it as at by from".split())
    freq = Counter(w for w in words if w not in stop)
    scored = []
    for i, s in enumerate(sents):
        toks = re.findall(r"[A-Za-z0-9']+", s.lower())
        if len(s) < min_len: continue
        score = sum(freq.get(w,0) for w in toks) / (len(toks)+1e-9)
        scored.append((score, i, s))
    if not scored: return " ".join(sents[:min(3,len(sents))])
    k = max(1, min(max_sentences, math.ceil(len(sents)*ratio)))
    choose = sorted(scored, reverse=True)[:k]
    ordered = [s for _,i,s in sorted(choose, key=lambda x: x[1])]
    return " ".join(ordered)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--txt_dir", default="output/txt")
    ap.add_argument("--out_dir", default="output/summaries")
    ap.add_argument("--ratio", type=float, default=0.15)
    ap.add_argument("--max_sentences", type=int, default=12)
    ap.add_argument("--min_sentence_len", type=int, default=40)
    args = ap.parse_args()

    pathlib.Path(args.out_dir).mkdir(parents=True, exist_ok=True)
    for p in pathlib.Path(args.txt_dir).glob("*.txt"):
        text = p.read_text(encoding="utf-8", errors="ignore")
        out = pathlib.Path(args.out_dir) / (p.stem + ".summary.txt")
        out.write_text(summarize(text, args.ratio, args.max_sentences, args.min_sentence_len), encoding="utf-8")
        print(f"Summary -> {out}")

if __name__ == "__main__":
    main()
