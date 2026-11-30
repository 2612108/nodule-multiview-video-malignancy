#!/bin/bash
# A5.3 DLCS block extraction (CPU only, 3 zips in parallel), then merge. Output local only (USB_SSD/paper6/dlcs).
cd /home/smart/paper6; P=logs/progress.txt; PY=/home/smart/paper4/venv_sybil/bin/python
echo "$(date -u '+%F %T') dlcs_prep start" >> $P
ls /media/smart/LUNG_HDD1/duke/ | grep zip | while read z; do b=${z%.zip}; [ -f /media/smart/USB_SSD/paper6/dlcs/parts/${b}_ids.csv ] || echo $z; done \
 | xargs -P 3 -I{} sh -c "nice -n 10 $PY -I src/dlcs_prep.py {} > logs/dlcs_prep_{}.log 2>&1 || echo \"\$(date -u '+%F %T') dlcs_prep FAIL {}\" >> $P"
$PY -I src/dlcs_prep.py --merge > logs/dlcs_prep_merge.log 2>&1 && echo "$(date -u '+%F %T') dlcs_prep DONE (merged)" >> $P || echo "$(date -u '+%F %T') dlcs_prep merge FAIL" >> $P
