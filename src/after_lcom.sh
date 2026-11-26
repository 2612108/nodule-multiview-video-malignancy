#!/bin/bash
# Bài 6 go/no-go starts only after the L-CoM-Diff re-evaluation chain has finished (user 23/11: "xong mấy việc kia thì làm việc này")
while systemctl --user is-active -q lcom_eval || systemctl --user is-active -q cf_chain1b; do sleep 300; done  # wait for L-CoM-Diff eval AND bài-5 training
cd /home/smart/paper6; echo "$(date -u '+%F %T') gonogo start" >> logs/progress.txt
PYTHONPATH=/home/smart/paper6/pylib /home/smart/paper_fm/venv/bin/python src/gonogo_views.py > logs/gonogo.log 2>&1
echo "$(date -u '+%F %T') gonogo exit $?" >> logs/progress.txt
