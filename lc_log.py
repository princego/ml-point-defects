#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt

data_train = pd.read_json('out/history_train.json')
data_val = pd.read_json('out/history_val.json')

plt.figure(figsize=(8,8))
font = {'family': 'Arial', 'size': 16}
plt.rc('font', **font)

plt.subplot(2, 1, 1)
plt.plot(data_train['loss'], label='Train')
plt.plot(data_val['loss'], label='Val')
plt.ylabel('Loss (eV)')
plt.yscale("log")
plt.legend()
plt.grid(axis='y', which='major', linestyle = '-', linewidth = 1)
plt.grid(axis='y', which='minor', linestyle = '--', linewidth = 0.5)


plt.title('Model 3: A rich')

plt.subplot(2, 1, 2)
plt.plot(data_train['mae'], label='Train')
plt.plot(data_val['mae'], label='Val')
plt.yscale("log")
plt.xlabel('Epochs'); plt.ylabel('MAE (eV)')
plt.grid(axis='y', which='major', linestyle = '-', linewidth = 1)
plt.grid(axis='y', which='minor', linestyle = '--', linewidth = 0.5)

plt.savefig('learning_curve_log.pdf', bbox_inches = 'tight')
