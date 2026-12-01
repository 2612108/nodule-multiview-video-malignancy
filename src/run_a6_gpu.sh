#!/bin/bash
# A6 (post hoc): planar fade ablation in DLCS. One GPU job: waits until p7_fix and p7_full are inactive, no other p6_* unit is active
# and GPU memory < 1500 MiB (other waiting p7_* queues are not waited for, to avoid a mutual wait).
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib; PY=/home/smart/paper_fm/venv/bin/python; P=logs/progress.txt
log(){ echo "$(date -u '+%F %T') $*" >> $P; }
busy(){ [ -n "$(systemctl --user list-units --state=active --no-legend --plain 'p6_*' 'p7_fix*' 'p7_full*' | awk '{print $1}' | grep -v '^p6_a6_gpu.service$')" ] || [ "$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1)" -gt 1500 ]; }
log "a6_gpu queued"
while true; do while busy; do sleep 600; done; sleep 120; busy || break; done
log "a6_gpu start"
$PY src/planar_ablation.py --variant fade --set dlcs > logs/planar_fade_dlcs.log 2>&1 || { log "a6_gpu STOPPED planar fade dlcs"; exit 1; }
$PY src/probes.py --encoder planar_fade/videomae-base --sets dlcs --settings V3 --tag _dlcs_abl_fade > logs/probes_dlcs_abl_fade.log 2>&1 || { log "a6_gpu STOPPED probes"; exit 1; }
log "A6 GPU DONE"
