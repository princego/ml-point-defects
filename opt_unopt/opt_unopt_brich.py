# importing packages
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# reading the data
df = pd.read_csv('opt_unopt.csv')

# selecting data < 15 eV
dfb_vac_le15 = df[(df['brich_vac']<15) & (df['brich_uo_vac'] <15)]
dfb_ant_le15 = df[(df['brich_ant']<15) & (df['brich_uo_ant'] <15)]
dfb_int_le15 = df[(df['brich_int']<15) & (df['brich_uo_int'] <15)]

# plotting the figure
plt.figure(figsize=(6,6))
font={'family':'Arial Narrow','size':18}
plt.rc('font',**font)

plt.plot(dfb_int_le15['brich_int'], dfb_int_le15['brich_uo_int'],'b^', markersize=10, markeredgecolor='dimgray', label='Int')
plt.plot(dfb_ant_le15['brich_ant'], dfb_ant_le15['brich_uo_ant'],'gs', markersize=8, markeredgecolor='dimgray', label='Ant')
plt.plot(dfb_vac_le15['brich_vac'], dfb_vac_le15['brich_uo_vac'],'o', color='r', markersize=10, markeredgecolor='dimgray', label='Vac')

line = np.linspace(-4, 16, 100)
plt.plot(line,line,'k-',linewidth=0.5) 

# postprocessing
plt.xlim(-4,16); plt.ylim(-4,16); 
plt.xlabel('$\Delta H$ (B-rich) (eV)');
plt.ylabel('$\Delta H$ (B-rich) unoptimized (eV)');
plt.legend();

major_ticks = np.arange(-4, 17, 4) # min, max+1, spacing
plt.xticks(major_ticks); plt.yticks(major_ticks)
plt.minorticks_on()

# saving the figure
plt.savefig('opt_unopt_brich.pdf',bbox_inches = 'tight')