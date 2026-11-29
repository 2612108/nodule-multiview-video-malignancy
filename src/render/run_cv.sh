for n in 128 256 512; do
 timeout 600 ../rv/bin/python -I cv_bench.py $n 2>&1 | grep -v "^\[INFO" | tail -4 & P=$!; peak=0
 while kill -0 $P 2>/dev/null; do m=$(nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits); [ $m -gt $peak ] && peak=$m; sleep 1; done
 echo "n=$n peakGPU=${peak}MiB"; done
