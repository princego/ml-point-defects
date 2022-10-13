#!/bin/bash

B="/scratch/bell/pgollap/34_ZB_native_defects"
for ((  n = 1;  n <= 312;  n++  ))
do
A=`head -$n $B/scripts/sysAB | tail -1 | cut -f 1`
C=`head -$n $B/scripts/sysDefect | tail -1 | cut -f 1`

# Gathering 312 POSCARS as #-POSCAR-AB-Defect.vasp in a directory ml_data
cp $B/$A/$C/NeutralUO/POSCAR $B/ml_data/$n-POSCAR-$A-$C.vasp

# Gathering the file names
echo $n-POSCAR-$A-$C.vasp >> ml_names

done
