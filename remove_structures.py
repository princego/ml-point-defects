import pandas as pd
import shutil

data = pd.read_csv('data_lt_15ev/id_prop_arich.csv')
data_full = pd.read_csv('data_lt_15ev/struc_all_names.csv')

origin = '/Users/prince/Box/34_ZB_ML/dataPreparation/data_lt_15ev/structures_all/'
target = '/Users/prince/Box/34_ZB_ML/dataPreparation/data_lt_15ev/structures_arich/'

for i in data['structures']:
    for j in data_full['struc_names']:
        if(i==j):
            shutil.copy(origin+i, target+i)
