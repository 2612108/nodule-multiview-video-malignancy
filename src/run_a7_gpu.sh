#!/bin/bash
# Amendment A7 GPU queue (post hoc; protocol/Protocol_v1_TLCR.md A7). One GPU job at a time.
# Before every GPU step: wait while ANY other p6_* or p7_* systemd user unit is active (paper-7 jobs have priority) or GPU memory
# > 1500 MiB; re-check every 120 s and start only after two consecutive clear checks 120 s apart.  Disk: before every GPU step the
# feature disk (/media/smart/USB_SSD) must keep >= 10 GB free after the step's worst case (render steps need 19 GB free, others 12 GB),
# otherwise the queue stops and logs it.  Resumable: finished steps are listed in logs/a7_gpu_done.txt and skipped; the sub-scripts
# are resumable too.  Progress -> logs/progress.txt.  Order (A7.4): pfr, planar fade (c), rc, rfr, rendered no-fade (c), rep1, rep2.
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib
PY=/home/smart/paper_fm/venv/bin/python; P=logs/progress.txt; DONE=logs/a7_gpu_done.txt; touch $DONE
ME=${UNIT_NAME:-p6_a7_gpu}; ALL=videomae-base,vjepa2,videomaev2
log(){ echo "$(date -u '+%F %T') $*" >> $P; }
units(){ systemctl --user list-units --state=active --no-legend --plain 'p6_*' 'p7_*' 2>/dev/null | awk '{print $1}' | grep -v -e "^$ME.service$"; }
gpu_mib(){ nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1; }
busy(){ [ -n "$(units)" ] || [ "$(gpu_mib)" -gt 1500 ]; }
gate(){ local w=0; while true; do
    if busy; then [ $w -eq 0 ] && log "a7_gpu waiting for GPU (active: $(units | tr '\n' ' '); GPU MiB $(gpu_mib))"; w=1; sleep 120; continue; fi
    sleep 120; busy && continue; [ $w -eq 1 ] && log "a7_gpu GPU free"; return; done; }
disk_ok(){ local need=$1 av; av=$(df -BG --output=avail /media/smart/USB_SSD | tail -1 | tr -dc 0-9)
  [ "$av" -ge "$need" ] || { log "a7_gpu STOPPED: /media/smart/USB_SSD has ${av} GB free, step needs ${need} GB (>= 10 GB margin)"; exit 3; }; }
step(){ n=$1; kind=$2; shift 2; grep -qx "$n" $DONE && return 0
  if [ "$kind" = gpu ] || [ "$kind" = render ]; then gate; disk_ok $([ "$kind" = render ] && echo 19 || echo 12); fi
  log "$n start"; "$@" > logs/$n.log 2>&1; r=$?; log "$n exit $r"; [ $r -eq 0 ] || { log "a7_gpu STOPPED at $n"; exit $r; }; echo "$n" >> $DONE; }
probes(){ local tag=$1 enc=$2; step probes_$tag cpu $PY src/probes.py --encoder $enc --sets nlst,dlcs --settings V3 --tag _$tag; }
log "a7_gpu queue launched"
# 1. (a2) planar, fixed-radius fade, three encoders
for s in luna25 nlst dlcs; do step a7_pfr_$s gpu $PY src/planar_ablation.py --variant fadefixed --set $s --encoders $ALL; done
for e in videomae-base vjepa2 videomaev2; do probes a7_pfr_$e planar_fadefixed/$e; done
log "A7 pfr DONE"
# 2. (c) planar fade (size-scaled, A5.4 b) for V-JEPA 2 and VideoMAE v2 (VideoMAE-base exists for all three sets)
for s in luna25 nlst dlcs; do step a7_pfade_$s gpu $PY src/planar_ablation.py --variant fade --set $s --encoders vjepa2,videomaev2; done
for e in vjepa2 videomaev2; do probes a7_pfade_$e planar_fade/$e; done
log "A7 planar fade DONE"
# 3. (b) non-path-traced ray casting, fixed zoom, three encoders
for s in luna25 nlst dlcs; do step a7_rc_$s gpu $PY src/render/raycast_encode.py --set $s --encs $ALL; done
for e in videomae-base vjepa2 videomaev2; do probes a7_rc_$e raycast_fixed/$e; done
log "A7 raycast DONE"
# 4. (a1) path-traced, fixed-radius fade, fixed zoom, three encoders
for s in luna25 nlst dlcs; do step a7_rfr_$s render /usr/bin/python3 src/render/run_render_queue.py $s --variant fixedr --modes fixed --encs $ALL; done
for e in videomae-base vjepa2 videomaev2; do probes a7_rfr_$e render_fixed_fixedr/$e; done
log "A7 rendered fixed-radius DONE"
# 5. (c) path-traced, no fade, fixed zoom, new render encoded with three encoders
for s in luna25 nlst dlcs; do step a7_rnf_$s render /usr/bin/python3 src/render/run_render_queue.py $s --variant nofade --modes fixed --encs $ALL --suffix _nofade7; done
for e in videomae-base vjepa2 videomaev2; do probes a7_rnf_$e render_fixed_nofade7/$e; done
log "A7 rendered no-fade DONE"
# 6. (d) two repeated renders of the main arm (A3 renderer, fixed zoom), NLST and DLCS only; scored with the original LUNA25 probes
for k in 1 2; do for s in nlst dlcs; do
  step a7_rep${k}_$s render /usr/bin/python3 src/render/run_render_queue.py $s --variant full --modes fixed --encs $ALL --suffix _rep$k
done; done
step a7_rep_scores cpu $PY src/a7_rep_scores.py
log "A7 repeats DONE"
step a7_eval cpu $PY src/a7_eval.py
log "A7 GPU QUEUE DONE"
