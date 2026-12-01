$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force logs, results | Out-Null

# Copy Memory: 10 tokens, one delimiter, 50 blank delay steps (61 positions).
python run_experiments.py --task copy --model lstm --hidden 128 --seeds 5 --epochs 40 --train-size 4000 --test-size 2000 --lr 0.001 --out results *> logs/copy_lstm128.log
python run_experiments.py --task copy --model lstm --hidden 256 --seeds 5 --epochs 40 --train-size 4000 --test-size 2000 --lr 0.001 --out results *> logs/copy_lstm256.log
python run_experiments.py --task copy --model gru --hidden 128 --seeds 5 --epochs 40 --train-size 4000 --test-size 2000 --lr 0.001 --out results *> logs/copy_gru128.log
python run_experiments.py --task copy --model tcn --hidden 32 --seeds 5 --epochs 40 --train-size 4000 --test-size 2000 --lr 0.001 --out results *> logs/copy_tcn.log
python run_experiments.py --task copy --model transformer --hidden 64 --seeds 5 --epochs 40 --train-size 4000 --test-size 2000 --lr 0.001 --out results *> logs/copy_transformer.log

# Adding Problem: the same protocol as run_adding.ps1 (lr 2e-2; T = 750 uses one seed).
& "$PSScriptRoot\run_adding.ps1"
