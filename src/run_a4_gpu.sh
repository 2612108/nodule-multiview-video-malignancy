#!/bin/bash
# A4/A5 GPU queue (one GPU job at a time). Before every GPU step: wait until no p7_* unit and no other p6_* unit (except the CPU-only
# p6_dlcs_prep) is active; check every 600 s, and re-check 120 s after the first clear check. Resumable: finished steps are listed in
# logs/a4_gpu_done.txt and skipped; the sub-scripts are resumable too. Order (A5.5): Figure 3, DLCS, planar ablations a-b,
# rendered ablations c-e; CPU probes follow their GPU step.
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib
PY=/home/smart/paper_fm/venv/bin/python; RPY=/home/smart/paper6/venv_render/bin/python; P=logs/progress.txt; DONE=logs/a4_gpu_done.txt; touch $DONE
ME=${UNIT_NAME:-p6_a4_gpu}
log(){ echo "$(date -u '+%F %T') $*" >> $P; }
units(){ systemctl --user list-units --state=active --no-legend --plain 'p7_crop_full*' 'p7_full*' 'p6_*' 2>/dev/null | awk '{print $1}' | grep -v -e "^$ME.service$" -e '^p6_dlcs_prep.service$'; }
busy(){ [ -n "$(units)" ] || [ "$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1)" -gt 1500 ]; }
gate(){ local w=0; while true; do
    if busy; then [ $w -eq 0 ] && log "a4_gpu waiting for GPU (active: $(units | tr '\n' ' '); GPU MiB $(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits | head -1))"; w=1; sleep 600; continue; fi
    sleep 120; busy && continue; [ $w -eq 1 ] && log "a4_gpu GPU free"; return; done; }
step(){ n=$1; kind=$2; shift 2; grep -qx "$n" $DONE && return 0; [ "$kind" = gpu ] && gate
  log "$n start"; "$@" > logs/$n.log 2>&1; r=$?; log "$n exit $r"; [ $r -eq 0 ] || { log "a4_gpu STOPPED at $n"; exit $r; }; echo "$n" >> $DONE; }
log "a4_gpu queue launched"
# 1. Figure 3 (+ ablation sheet), minutes
step fig3_render gpu $RPY -I src/render/fig3_render.py
# 2. DLCS held-out cohort (A4.4/A5.3): needs the CPU block extraction
while ! grep -q "dlcs_prep DONE" $P; do systemctl --user is-active -q p6_dlcs_prep || { log "a4_gpu STOPPED: dlcs_prep not done"; exit 1; }; sleep 300; done
for e in videomae-base vjepa2 videomaev2; do step feats_dlcs_$e gpu $PY src/feats.py --set dlcs --encoder $e --views axes; done
step render_dlcs gpu /usr/bin/python3 src/render/run_render_queue.py dlcs
for e in videomae-base vjepa2 videomaev2; do
  step probes_dlcs_planar_$e cpu $PY src/probes.py --encoder $e --sets dlcs --settings V3 --tag _dlcs_planar_$e
  for m in fixed adaptive; do step probes_dlcs_r${m}_$e cpu $PY src/probes.py --encoder render_$m/$e --sets dlcs --settings V3 --tag _dlcs_r${m}_$e; done
done
log "A4 DLCS FEATURES AND PROBES DONE"
# 3. planar ablations (a) jpeg, (b) fade
for v in jpeg fade; do
  for s in luna25 nlst; do step planar_${v}_$s gpu $PY src/planar_ablation.py --variant $v --set $s; done
  step probes_abl_$v cpu $PY src/probes.py --encoder planar_$v/videomae-base --sets nlst --settings V3 --tag _abl_$v
done
# 4. rendered ablations (c) unlit, (d) half orbit, (e) no fade: fixed zoom, VideoMAE-base
for v in unlit half nofade; do
  for s in luna25 nlst; do step render_${s}_$v gpu /usr/bin/python3 src/render/run_render_queue.py $s --variant $v --modes fixed --encs videomae-base; done
  step probes_abl_$v cpu $PY src/probes.py --encoder render_fixed_$v/videomae-base --sets nlst --settings V3 --tag _abl_$v
done
log "A4 GPU QUEUE DONE"
