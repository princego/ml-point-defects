#!/bin/bash
#B=`pwd`
B="/scratch/bell/pgollap/34_ZB_native_defects2"
for ((  n = 1;  n <= 312;  n++  ))
do
A=`head -$n $B/scripts/sysAB | tail -1 | cut -f 1`
C=`head -$n $B/scripts/sysDefect | tail -1 | cut -f 1`

cd $B/$A/$C/NeutralUO
grep "free  energy" OUTCAR | awk '{print $5}' | tail -1 >> $B/unopt_def_str/unopt_toten_spe

done
