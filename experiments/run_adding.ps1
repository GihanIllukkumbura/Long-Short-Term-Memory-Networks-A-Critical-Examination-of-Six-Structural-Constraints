$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force logs, results | Out-Null

# Adding Problem rerun.  A learning rate of 2e-2 is used for this regression task
# because 1e-3 remained trapped at the constant-output solution (MSE 1/6) for 40
# epochs even at T = 50.  The same rate is used at every length and for both cells.
# T <= 400 uses three seeds; T = 750 uses one seed because a single run costs about
# one hour on the available four-core CPU.  This restriction is disclosed in the
# manuscript.
foreach ($t in 50, 100, 200, 400) {
    python run_experiments.py --task adding --model lstm --hidden 128 --seeds 3 --epochs 40 --train-size 3000 --test-size 1000 --seq-len $t --lr 0.02 --out results *> "logs/adding_lstm_T$t.log"
}
python run_experiments.py --task adding --model lstm --hidden 128 --seeds 1 --epochs 40 --train-size 3000 --test-size 1000 --seq-len 750 --lr 0.02 --out results *> logs/adding_lstm_T750.log
python run_experiments.py --task adding --model gru --hidden 128 --seeds 1 --epochs 40 --train-size 3000 --test-size 1000 --seq-len 750 --lr 0.02 --out results *> logs/adding_gru_T750.log
