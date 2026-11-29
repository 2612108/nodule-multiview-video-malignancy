#!/bin/bash
# A3 after LUNA25 rendering: probes + V4 attention for 3 encoders x 2 zoom modes (LUNA25 CV only), then the go/no-go comparison.
cd /home/smart/paper6; export PYTHONPATH=/home/smart/paper6/pylib; PY=/home/smart/paper_fm/venv/bin/python; P=logs/progress.txt
while systemctl --user is-active -q p6_render_luna25; do sleep 300; done
grep -q "render_luna25 DONE" $P || { echo "$(date '+%F %T') render_cv STOPPED: rendering not done" >> $P; exit 1; }
step(){ n=$1; shift; echo "$(date '+%F %T') $n start" >> $P; "$@" > logs/$n.log 2>&1; r=$?; echo "$(date '+%F %T') $n exit $r" >> $P; [ $r -eq 0 ] || { echo "$(date '+%F %T') render_cv STOPPED at $n" >> $P; exit $r; }; }
for m in fixed adaptive; do for e in videomae-base vjepa2 videomaev2; do
  step probes_r${m}_${e} $PY src/probes.py --encoder render_${m}/${e} --sets "" --settings V2,V3,B1,B7 --tag _r${m}_${e}
  step v4_r${m}_${e} $PY src/view_attention.py --encoder render_${m}/${e} --sets "" --tag _r${m}_${e}
done; done
step render_compare $PY src/render/render_compare.py
echo "$(date '+%F %T') RENDER CV DONE" >> $P
