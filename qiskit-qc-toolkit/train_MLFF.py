import subprocess
import os

# Clean previous checkpoints. IMPORTANT!
os.system("rm -r checkpoints/")

# Train our model
subprocess.call("mace_run_train --name=\"H2\" --train_file=\"../dataset/train_H2.xyz\" --valid_fraction=0.1  --E0s=\'average\' --model=\"MACE\" --num_interactions=2 --num_channels=32 --max_L=1 --correlation=3 --r_max=4.0 --forces_weight=1 --energy_weight=1 --batch_size=2 --valid_batch_size=2 --max_num_epochs=600 --lr=0.01 --eval_interval=2 --ema --ema_decay=0.99 --default_dtype=\"float32\" --device=cuda --seed=123", shell = True)

os.system("cp H2.model ../model/H2.model")