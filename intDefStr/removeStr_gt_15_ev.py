import pandas as pd
import shutil
import os

data=pd.read_csv('id_prop_with_header_all.csv') # it should have col1: structure and col2: energy
data_clean = data[data['energy']<15].copy()
data_clean.to_csv('id_prop_lt_15ev.csv') #writes a csv file with structures and energies <15 eV

data_outlier = data[data['energy']>15].copy()
data_outlier.to_csv('id_prop_gt_15ev.csv') #writes a csv file with structures and energies >15 eV

# saving structures <15 eV and >15 eV to their directories. Origin directory should have all the structures
origin = '/path_to_all_vasp_files/'

# !**** create 2 directories manually for where you want to collect new data and outliers
target = '/path_to_collect_structures/'
target_outliers = '/path_to_collect_outlier_sructures/'

# saves structures <15 eV
for i in data_clean['structure']:
    for j in data['structure']:
        if(i==j):
            shutil.copy(origin+i, target+i)

# saves structures >15 eV
a = data['structure'].tolist()
b = data_clean['structure'].tolist()
for struct in a:
    if struct not in b:
        shutil.copy(origin+struct, target_outliers+struct)
