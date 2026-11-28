#!/bin/bash
# Paper 6, 28/11/2026: rotation retest (protocol J6) then VideoMAE v2 secondary encoder (user-approved trust of pinned remote code).
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib; PY=/home/smart/paper_fm/venv/bin/python; P=logs/progress.txt
step(){ n=$1; shift; echo "$(date -u '+%F %T') $n start" >> $P; "$@" > logs/$n.log 2>&1; r=$?; echo "$(date -u '+%F %T') $n exit $r" >> $P; [ $r -eq 0 ] || { echo "$(date -u '+%F %T') v2_retest queue STOPPED at $n" >> $P; exit $r; }; }
step rotation_retest $PY src/rotation_retest.py
step vmae2_luna25 $PY src/feats.py --set luna25 --encoder videomaev2
step vmae2_nlst $PY src/feats.py --set nlst --encoder videomaev2
step vmae2_probes $PY src/probes.py --encoder videomaev2 --sets nlst --tag _videomaev2
step vmae2_v4 $PY src/view_attention.py --encoder videomaev2 --sets nlst --tag _videomaev2
step vmae2_external $PY src/eval_external.py _videomaev2
step encoder_compare3 $PY src/encoder_compare3.py
echo "$(date -u '+%F %T') V2_RETEST QUEUE DONE" >> $P
