# This script gathers the structures both < 15 eV and > 15 eV (outliers) to their respective directories
import pandas as pd
import shutil

data = pd.read_csv('data_lt_15ev/id_prop_arich.csv')
data_full = pd.read_csv('data_lt_15ev/struc_all_names.csv')

origin = '/Users/prince/Box/34_ZB_ML/dataPreparation/data_lt_15ev/structures_all/'
target = '/Users/prince/Box/34_ZB_ML/dataPreparation/data_lt_15ev/structures_arich/'

# saves the structures < 15 eV to a new directory
for i in data['structures']:
    for j in data_full['struc_names']:
        if(i==j):
            shutil.copy(origin+i, target+i)
            
# saves the structures > 15 eV (outliers) to a new directory
origin = '/Users/prince/Box/34_ZB_ML/dataPreparation/data_lt_15ev/structures_all/'
target_outliers = '/Users/prince/Box/34_ZB_ML/dataPreparation/data_lt_15ev/structures_arich_outliers/'

a = data_full['struc_names'].tolist()
b = data['structures'].tolist()

for struct in a:
    if struct not in b:
        shutil.copy(origin+struct, target_outliers+struct)
