import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# importing data
data = pd.read_csv("out/prediction_results_train_set.csv")
data1 = pd.read_csv("out/prediction_results_test_set.csv")

plt.figure(figsize=(6,6))
font = {'family': 'Arial', 'size': 14}
plt.rc('font', **font)

plt.plot(data['target'], data['prediction'],'o', label='Train set') # plots train set
plt.plot(data1['target'], data1['prediction'],'o', label='Test set') # plots test set

# To plot 45 degree line
min=-2 # min value in your data
max=25 # max value in your data
line=np.linspace(min,max,100)
plt.plot(line, line, 'k-', linewidth=0.5) 

plt.xlim(min,max); plt.ylim(min,max) # setting the same limits as 45 degree line
plt.legend()

plt.xlabel('Prediction')
plt.ylabel('Target')
plt.title('Title')

plt.savefig('parity.pdf',bbox_inches='tight')
