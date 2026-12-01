"""Driver (system python3): render a block set in chunks with 2 parallel Clara Viz workers (one Renderer per process), encode each
finished chunk with the frozen video encoders, then delete the chunk's JPEG payload (only .info.npy is kept).  At most MAX_PENDING
rendered-but-not-encoded chunks exist on disk.  Resumable: chunks with .enc are skipped.
usage: run_render_queue.py SET [--variant full|unlit|half|nofade] [--modes fixed,adaptive] [--encs a,b,c]
  SET = luna25 | nlst | dlcs.  variant != full writes features to render_{mode}_{variant}/{encoder} (A5.4 ablations)."""
import os, sys, subprocess, time, datetime, argparse

ap = argparse.ArgumentParser(); ap.add_argument("set"); ap.add_argument("--variant", default="full")
ap.add_argument("--modes", default="fixed,adaptive"); ap.add_argument("--encs", default="videomae-base,vjepa2,videomaev2")
ap.add_argument("--suffix", default=None, help="A7: output tag overriding the variant suffix (e.g. _rep1, _nofade7)"); a = ap.parse_args()
SET = a.set; O = "/home/smart/paper6"
N = {"luna25": 6163, "nlst": 4519}.get(SET)
if N is None:  # system python3 has no numpy: row count from the index written next to the block file
    N = sum(1 for _ in open(f"/media/smart/USB_SSD/paper6/{SET}/{SET}_index.csv")) - 1
CH = 300; WORKERS = 2; MAX_PENDING = 4; SUF = a.suffix if a.suffix is not None else ("" if a.variant == "full" else f"_{a.variant}")
OUT = f"/media/smart/USB_SSD/paper6/render_chunks/{SET}{SUF}"; os.makedirs(OUT, exist_ok=True)
RPY = f"{O}/venv_render/bin/python"; EPY = "/home/smart/paper_fm/venv/bin/python"; LOG = f"{O}/logs"; TAG = f"render_{SET}{SUF}"


def progress(msg):
    with open(f"{LOG}/progress.txt", "a") as f: f.write(f"{datetime.datetime.utcnow():%Y-%m-%d %H:%M:%S} {msg}\n")


chunks = [(s, min(s + CH, N)) for s in range(0, N, CH)]
stem = lambda s, e: f"{OUT}/{SET}_{s:05d}_{e:05d}"
todo = [c for c in chunks if not os.path.exists(stem(*c) + ".enc")]
progress(f"{TAG} start: {len(todo)}/{len(chunks)} chunks to do (variant {a.variant}, modes {a.modes}, encoders {a.encs})")
running = {}; queue = [c for c in todo if not os.path.exists(stem(*c) + ".done")]; t0 = time.time()
for c in todo:
    while not os.path.exists(stem(*c) + ".done"):
        for k, p in list(running.items()):
            if p.poll() is not None:
                if p.returncode != 0: progress(f"{TAG} STOPPED: render {k} exit {p.returncode}"); sys.exit(1)
                del running[k]
        pending = sum(1 for d in chunks if os.path.exists(stem(*d) + ".done") and not os.path.exists(stem(*d) + ".enc"))
        while queue and len(running) < WORKERS and pending + len(running) < MAX_PENDING:
            s, e = queue.pop(0)
            running[(s, e)] = subprocess.Popen([RPY, "-I", f"{O}/src/render/render_set.py", "--set", SET, "--start", str(s), "--end", str(e), "--out", OUT,
                                                "--variant", a.variant, "--modes", a.modes],
                                               stdout=open(f"{LOG}/{TAG}_{s:05d}.log", "w"), stderr=subprocess.STDOUT)
        time.sleep(5)
    env = dict(os.environ, PYTHONPATH=f"{O}/pylib")
    r = subprocess.run([EPY, f"{O}/src/render/encode_render.py", "--chunk", stem(*c), "--n_total", str(N), "--modes", a.modes, "--encs", a.encs, "--suffix", SUF],
                       env=env, stdout=open(f"{LOG}/encode_{SET}{SUF}_{c[0]:05d}.log", "w"), stderr=subprocess.STDOUT)
    if r.returncode != 0: progress(f"{TAG} STOPPED: encode {c} exit {r.returncode}"); sys.exit(1)
    for ext in (".bin", ".idx.npy"): os.remove(stem(*c) + ext)
    progress(f"{TAG} chunk {c[0]}-{c[1]} encoded ({(time.time() - t0) / 3600:.1f} h)")
for p in running.values(): p.wait()
progress(f"{TAG} DONE")
