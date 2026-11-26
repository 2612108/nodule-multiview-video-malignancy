#!/bin/bash
# 23/11: free the GPU for the bài-6 go/no-go: wait for the bài-5 LDM 20k checkpoint, pause LDM training, run go/no-go, resume LDM.
until grep -q "'it': 20000" /home/smart/paper_cf/logs/train_ldm.log; do sleep 30; done; sleep 240   # checkpoint is written right after the log line
python3 -c "import torch" 2>/dev/null; ck=$(/home/smart/paper_fm/venv/bin/python -c "import torch;print(torch.load('/home/smart/paper_cf/weights/ldm.pt',map_location='cpu')['it'])")
echo "$(date -u '+%F %T') ldm checkpoint it=$ck; pausing LDM training" >> /home/smart/paper_cf/logs/progress.txt
[ "$ck" = "20000" ] || { echo "$(date -u '+%F %T') checkpoint not 20000 ($ck) - not pausing" >> /home/smart/paper_cf/logs/progress.txt; exit 1; }
systemctl --user stop cf_chain1b; systemctl --user stop p6_gonogo
cd /home/smart/paper6; echo "$(date -u '+%F %T') gonogo start" >> logs/progress.txt
PYTHONPATH=/home/smart/paper6/pylib /home/smart/paper_fm/venv/bin/python src/gonogo_views.py > logs/gonogo.log 2>&1
echo "$(date -u '+%F %T') gonogo exit $?" >> logs/progress.txt
cd /home/smart/paper_cf; echo "$(date -u '+%F %T') ldm resume" >> logs/progress.txt
/home/smart/paper_fm/venv/bin/python src/train_ldm.py --steps 120000 --resume >> logs/train_ldm.log 2>&1; echo "$(date -u '+%F %T') ldm train exit $?" >> logs/progress.txt
echo "$(date -u '+%F %T') CHAIN1 DONE" >> logs/progress.txt
