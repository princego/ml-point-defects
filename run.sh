#!/bin/bash
#SBATCH -A partner
#SBATCH --nodes=4
#SBATCH --gpus-per-node=1
#SBATCH -t 00:30:00
#SBATCH --job-name 34-ZB-native-defects

cd $SLURM_SUBMIT_DIR

root_dir="/home/pgollap/model3/arich/data"
config_file="/home/pgollap/bin/config_example.json"

#my parameters
epochs=50
batch_size=32

train_folder.py --root_dir $root_dir --epochs $epochs --batch_size $batch_size --config $config_file --output_dir="out" > log
