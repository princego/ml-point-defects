import pandas as pd
import numpy as np
df_amk = pd.read_excel("/Users/prince/Box/34_ZB_ML/34_ZB_AMK.xlsx",sheet_name="Sheet1")
df_pg = pd.read_excel("/Users/prince/Box/34_ZB_ML/34_ZB_ML.xlsx",sheet_name="toten_diff")

df=open('/Users/prince/Box/34_ZB_ML/dataPreparation/form_energies.csv','w')
df.write('AB, defect, deltaH_Arich, deltaH_Brich \n')
df.close()

# prepare for the first 300 defects
df=open('/Users/prince/Box/34_ZB_ML/dataPreparation/form_energies1.csv','a')
begin = np.linspace(0,290, 30) # creates an array from 0 to 290 with interval of 10 (total 30 values)
for p in range(len(begin)):
    end   = begin[p]+9
    AB_pg      = df_pg.loc[begin[p]:end,'AB'].to_list()
    defect_pg  = df_pg.loc[begin[p]:end,'defect'].to_list()

    AB_amk     = df_amk.loc[begin[p]:end,'AB'].to_list()
    defect_amk = df_amk.loc[begin[p]:end,'Defect'].to_list()

    deltaH_Arich = df_amk.loc[begin[p]:end,'Delta_H_A_rich'].to_list()
    deltaH_Brich = df_amk.loc[begin[p]:end,'Delta_H_B_rich'].to_list()

    for i in range(len(defect_pg)):
        df.write(str(AB_pg[i]))
        df.write(',')
        for j in range(len(defect_amk)):
            if defect_pg[i] == defect_amk[j]:
                #print(defect_pg[i], '\t' ,deltaH_Arich[j], '\t' ,deltaH_Brich[j]);
                df.write(str(defect_pg[i]))
                df.write(',')
                df.write(str(deltaH_Arich[j]))
                df.write(',')
                df.write(str(deltaH_Brich[j]))
                df.write('\n')
df.close()

# prepare for the next 12 defects
df=open('/Users/prince/Box/34_ZB_ML/dataPreparation/form_energies1.csv','a')
begin = np.linspace(300,309, 4) # creates an array from 330 to 309 with interval of 3 (total 4 values)
for p in range(len(begin)):
    end   = begin[p]+2
    AB_pg      = df_pg.loc[begin[p]:end,'AB'].to_list()
    defect_pg  = df_pg.loc[begin[p]:end,'defect'].to_list()

    AB_amk     = df_amk.loc[begin[p]:end,'AB'].to_list()
    defect_amk = df_amk.loc[begin[p]:end,'Defect'].to_list()

    deltaH_Arich = df_amk.loc[begin[p]:end,'Delta_H_A_rich'].to_list()
    deltaH_Brich = df_amk.loc[begin[p]:end,'Delta_H_B_rich'].to_list()

    for i in range(len(defect_pg)):
        df.write(str(AB_pg[i]))
        df.write(',')
        for j in range(len(defect_amk)):
            if defect_pg[i] == defect_amk[j]:
                #print(defect_pg[i], '\t' ,deltaH_Arich[j], '\t' ,deltaH_Brich[j]);
                df.write(str(defect_pg[i]))
                df.write(',')
                df.write(str(deltaH_Arich[j]))
                df.write(',')
                df.write(str(deltaH_Brich[j]))
                df.write('\n')
df.close()
