#!/bin/bash
# Paper 6 secondary encoder (protocol J7): V-JEPA 2 ViT-L features for LUNA25 (all 13 axes + axial) and NLST, frozen fp16.
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib; PY=/home/smart/paper_fm/venv/bin/python; P=logs/progress.txt
step(){ n=$1; shift; echo "$(date '+%F %T') $n start" >> $P; "$@" > logs/$n.log 2>&1; r=$?; echo "$(date '+%F %T') $n exit $r" >> $P; [ $r -eq 0 ] || { echo "$(date '+%F %T') vjepa2 queue STOPPED at $n" >> $P; exit $r; }; }
step vjepa2_luna25 $PY src/feats.py --set luna25 --encoder vjepa2
step vjepa2_nlst $PY src/feats.py --set nlst --encoder vjepa2
echo "$(date '+%F %T') VJEPA2 QUEUE DONE" >> $P
