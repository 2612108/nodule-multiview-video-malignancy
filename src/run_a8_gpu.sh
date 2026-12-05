#!/bin/bash
# Amendment A8 GPU queue (post hoc; protocol A8): rendered arm with visible ground glass ("rgg", variant ggo), fixed zoom, three encoders.
# One GPU job at a time; waits while any other p6_*/p7_* unit except the CPU-only p6_luna25base_nlst is active. Resumable (logs/a8_gpu_done.txt).
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib
PY=/home/smart/paper_fm/venv/bin/python; P=logs/progress.txt; DONE=logs/a8_gpu_done.txt; touch $DONE; ALL=videomae-base,vjepa2,videomaev2
log(){ echo "$(date -u '+%F %T') $*" >> $P; }
units(){ systemctl --user list-units --state=active --no-legend --plain 'p6_*' 'p7_*' 2>/dev/null | awk '{print $1}' | grep -v -e "^p6_a8_gpu.service$" -e "^p6_luna25base_nlst.service$"; }
gate(){ while [ -n "$(units)" ]; do sleep 120; done; }
disk_ok(){ local av; av=$(df -BG --output=avail /media/smart/USB_SSD | tail -1 | tr -dc 0-9); [ "$av" -ge 19 ] || { log "a8_gpu STOPPED: USB_SSD ${av} GB free (< 19 GB)"; exit 3; }; }
step(){ n=$1; kind=$2; shift 2; grep -qx "$n" $DONE && return 0
  if [ "$kind" = render ]; then gate; disk_ok; fi
  log "$n start"; "$@" > logs/$n.log 2>&1; r=$?; log "$n exit $r"; [ $r -eq 0 ] || { log "a8_gpu STOPPED at $n"; exit $r; }; echo "$n" >> $DONE; }
log "a8_gpu queue launched"
for s in luna25 nlst dlcs; do step a8_rgg_$s render /usr/bin/python3 src/render/run_render_queue.py $s --variant ggo --modes fixed --encs $ALL; done
for e in videomae-base vjepa2 videomaev2; do step probes_a8_rgg_$e cpu $PY src/probes.py --encoder render_fixed_ggo/$e --sets nlst,dlcs --settings V3 --tag _a8_rgg_$e; done
log "A8 GPU QUEUE DONE"
