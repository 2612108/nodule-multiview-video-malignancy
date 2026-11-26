#!/bin/bash
# Bài 6 GPU/CPU queue (written 26/11/2026; NOT auto-started). One GPU job at a time: waits until the bài-5 units have finished.
# Order: GPU 2 (LUNA25 axial) -> 3 (NLST) -> 4 (LIDC, CIRDataset) -> 6 (V4 view attention); then CPU 5 (probes) -> 8 (interpret, gives H4)
#        -> 7 (external, Holm over H1-H4 needs interpret.json) -> 10 (budget). Stops at the first failure. Optional encoders are not queued.
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib; PY=/home/smart/paper_fm/venv/bin/python; P=logs/progress.txt
while systemctl --user is-active -q cf_chain_v2 || systemctl --user is-active -q cf_edit_queue; do sleep 300; done
echo "$(date -u '+%F %T') run_queue start" >> $P
step() { local name=$1; shift; echo "$(date -u '+%F %T') $name start" >> $P; "$@" > logs/$name.log 2>&1; local e=$?
         echo "$(date -u '+%F %T') $name exit $e" >> $P; [ $e -eq 0 ] || { echo "$(date -u '+%F %T') run_queue STOPPED at $name" >> $P; exit $e; }; }
[ -f /media/smart/USB_SSD/paper6/cir_blocks.npy ] || step prep_cir $PY src/feats.py --prep_cir
step feats_luna25_axial $PY src/feats.py --set luna25
step feats_nlst $PY src/feats.py --set nlst
step feats_lidc $PY src/feats.py --set lidc
step feats_cir $PY src/feats.py --set cir
step view_attention $PY src/view_attention.py --device cuda
step probes $PY src/probes.py --settings V1,V2,V3,B1,B7
step interpret $PY src/interpret.py
step eval_external $PY src/eval_external.py
step budget $PY src/budget.py
echo "$(date -u '+%F %T') run_queue DONE" >> $P
