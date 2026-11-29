#!/bin/bash
# A3 stage 2, only if the LUNA25 go/no-go said go: render + encode NLST, refit probes / V4 with NLST scoring (tags _rx*), external test.
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib; PY=/home/smart/paper_fm/venv/bin/python; P=logs/progress.txt
while systemctl --user is-active -q p6_render_cv; do sleep 300; done
grep -q "RENDER CV DONE" $P || { echo "$(date '+%F %T') render_nlst STOPPED: CV stage not done" >> $P; exit 1; }
$PY -c "import json,sys; sys.exit(0 if json.load(open('results/render_cv_compare.json'))['go'] else 3)" || { echo "$(date '+%F %T') render_nlst NOT RUN: LUNA25 no-go" >> $P; exit 0; }
step(){ n=$1; shift; echo "$(date '+%F %T') $n start" >> $P; "$@" > logs/$n.log 2>&1; r=$?; echo "$(date '+%F %T') $n exit $r" >> $P; [ $r -eq 0 ] || { echo "$(date '+%F %T') render_nlst STOPPED at $n" >> $P; exit $r; }; }
step render_nlst /usr/bin/python3 src/render/run_render_queue.py nlst
for m in fixed adaptive; do for e in videomae-base vjepa2 videomaev2; do
  step probesx_r${m}_${e} $PY src/probes.py --encoder render_${m}/${e} --sets nlst --settings V3 --tag _rx${m}_${e}
  step v4x_r${m}_${e} $PY src/view_attention.py --encoder render_${m}/${e} --sets nlst --tag _rx${m}_${e}
done; done
step render_external $PY src/render/render_external.py
echo "$(date '+%F %T') RENDER NLST DONE" >> $P
