# Plotting parity plot: MAE needs to be supplied if the values needs to be written on the figure

#!/usr/bin/env python3
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

train = pd.read_csv("out/prediction_results_train_set.csv")
val   = pd.read_csv("out/prediction_results_val_set.csv")
test  = pd.read_csv("out/prediction_results_test_set.csv")
mae   = pd.read_csv("mae.csv")

train_mae = round(mae['Train_MAE'][0],2)
test_mae  = round(mae['Test MAE'][0],2)
val_mae   = round(mae['Val_MAE'][0],2)

plt.figure(figsize=(8,8))
font = {'family': 'Arial', 'size': 16}
plt.rc('font', **font)

plt.plot(train['target'], train['prediction'],'o', label="Train set")
plt.plot(test['target'], test['prediction'],'^', label="Test set")
plt.plot(val['target'], val['prediction'],'s', label="Val set")

# 45 degree line
#plt.plot(train['target'],train['target'],'k-', linewidth=0.5)

min=-1
max=15
line=np.linspace(min,max,100)
# 45 degree line
plt.plot(line, line, 'k-', linewidth=0.5)

plt.xlim(min,max); plt.ylim(min,max)

plt.legend()
plt.xlabel('DFT formation energy (eV)')
plt.ylabel('ALIGNN formation energy (eV)')
plt.title('Model 1: A-rich')
plt.figtext(0.55,0.25, 'Train_MAE = %4.2f eV' % (train_mae))
plt.figtext(0.55,0.21,  'Test_MAE  = %4.2f eV' % (test_mae))
plt.figtext(0.55,0.17, 'Val_MAE   = %4.2f eV' % (val_mae))

plt.savefig('parity.pdf',bbox_inches='tight')
