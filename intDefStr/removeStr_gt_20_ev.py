import pandas as pd
import shutil
import os

data=pd.read_csv('id_prop_with_header.csv') # it should have col1: structure and col2: energy
data_le_20 = data[data['energy']<20].copy()
#writes a csv file with structures and energies <20 eV
data_le_20.to_csv('lt_20_ev/id_prop_lt_20ev.csv')

# saving structures <20 eV and >20 eV to their directories. Origin directory should have all the structures
origin = '/Users/prince/Box/34_ZB_ML/dataPreparationInt/lt_20_ev/structures_all/'
target = '/Users/prince/Box/34_ZB_ML/dataPreparationInt/lt_20_ev/structures_lt_20/'
target_outliers = '/Users/prince/Box/34_ZB_ML/dataPreparationInt/lt_20_ev/structures_gt_20/'

# saves structures <20 eV
for i in data_le_20['structure']:
    for j in data['structure']:
        if(i==j):
            shutil.copy(origin+i, target+i)

# saves structures >20 eV
a = data['structure'].tolist()
b = data_le_20['structure'].tolist()
for struct in a:
    if struct not in b:
        shutil.copy(origin+struct, target_outliers+struct)     
