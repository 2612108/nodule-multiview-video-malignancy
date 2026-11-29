"""Driver (system python3): render a block set in chunks with 2 parallel Clara Viz workers (one Renderer per process), encode each
finished chunk with the 3 frozen video encoders, then delete the chunk's JPEG payload (only .info.npy is kept).  At most MAX_PENDING
rendered-but-not-encoded chunks exist on disk.  usage: run_render_queue.py luna25|nlst"""
import os, sys, subprocess, time, datetime

SET = sys.argv[1]; N = {"luna25": 6163, "nlst": 4519}[SET]; CH = 300; WORKERS = 2; MAX_PENDING = 4
O = "/home/smart/paper6"; OUT = f"/media/smart/USB_SSD/paper6/render_chunks/{SET}"; os.makedirs(OUT, exist_ok=True)
RPY = f"{O}/venv_render/bin/python"; EPY = "/home/smart/paper_fm/venv/bin/python"; LOG = f"{O}/logs"


def progress(msg):
    with open(f"{LOG}/progress.txt", "a") as f: f.write(f"{datetime.datetime.utcnow():%Y-%m-%d %H:%M:%S} {msg}\n")


chunks = [(s, min(s + CH, N)) for s in range(0, N, CH)]
stem = lambda s, e: f"{OUT}/{SET}_{s:05d}_{e:05d}"
todo = [c for c in chunks if not os.path.exists(stem(*c) + ".enc")]
progress(f"render_{SET} start: {len(todo)}/{len(chunks)} chunks to do")
running = {}; queue = [c for c in todo if not os.path.exists(stem(*c) + ".done")]; t0 = time.time()
for c in todo:
    while not os.path.exists(stem(*c) + ".done"):
        for k, p in list(running.items()):
            if p.poll() is not None:
                if p.returncode != 0: progress(f"render_{SET} STOPPED: render {k} exit {p.returncode}"); sys.exit(1)
                del running[k]
        pending = sum(1 for d in chunks if os.path.exists(stem(*d) + ".done") and not os.path.exists(stem(*d) + ".enc"))
        while queue and len(running) < WORKERS and pending + len(running) < MAX_PENDING:
            s, e = queue.pop(0)
            running[(s, e)] = subprocess.Popen([RPY, "-I", f"{O}/src/render/render_set.py", "--set", SET, "--start", str(s), "--end", str(e), "--out", OUT],
                                               stdout=open(f"{LOG}/render_{SET}_{s:05d}.log", "w"), stderr=subprocess.STDOUT)
        time.sleep(5)
    env = dict(os.environ, PYTHONPATH=f"{O}/pylib")
    r = subprocess.run([EPY, f"{O}/src/render/encode_render.py", "--chunk", stem(*c), "--n_total", str(N)], env=env,
                       stdout=open(f"{LOG}/encode_{SET}_{c[0]:05d}.log", "w"), stderr=subprocess.STDOUT)
    if r.returncode != 0: progress(f"render_{SET} STOPPED: encode {c} exit {r.returncode}"); sys.exit(1)
    for ext in (".bin", ".idx.npy"): os.remove(stem(*c) + ext)
    progress(f"render_{SET} chunk {c[0]}-{c[1]} encoded ({(time.time() - t0) / 3600:.1f} h)")
for p in running.values(): p.wait()
progress(f"render_{SET} DONE")
