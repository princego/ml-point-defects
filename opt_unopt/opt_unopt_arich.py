# importing packages
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# reading the data
df = pd.read_csv('opt_unopt.csv')

# selecting data < 15 eV
dfa_vac_le15 = df[(df['arich_vac']<15) & (df['arich_uo_vac'] <15)]
dfa_ant_le15 = df[(df['arich_ant']<15) & (df['arich_uo_ant'] <15)]
dfa_int_le15 = df[(df['arich_int']<15) & (df['arich_uo_int'] <15)]

# plotting the figure
plt.figure(figsize=(6,6))
font={'family':'Arial Narrow','size':18}
plt.rc('font',**font)

plt.plot(dfa_int_le15['arich_int'], dfa_int_le15['arich_uo_int'],'b^', markersize=10, markeredgecolor='dimgray', label='Int')
plt.plot(dfa_ant_le15['arich_ant'], dfa_ant_le15['arich_uo_ant'],'gs', markersize=8, markeredgecolor='dimgray', label='Ant')
plt.plot(dfa_vac_le15['arich_vac'], dfa_vac_le15['arich_uo_vac'],'o', color='r', markersize=10, markeredgecolor='dimgray', label='Vac')

line = np.linspace(-4, 16, 100)
plt.plot(line,line,'k-',linewidth=0.5) 

# postprocessing
plt.xlim(-4,16); plt.ylim(-4,16); 
plt.xlabel('$\Delta H$ (A-rich) (eV)');
plt.ylabel('$\Delta H$ (A-rich) unoptimized (eV)');
plt.legend();

major_ticks = np.arange(-4, 17, 4) # min, max+1, spacing
plt.xticks(major_ticks); plt.yticks(major_ticks)
plt.minorticks_on()

# saving the figure
plt.savefig('opt_unopt_arich.pdf',bbox_inches = 'tight')