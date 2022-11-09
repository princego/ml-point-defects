#!/bin/bash
# this codes takes the energies from CONTCARs
#B=`pwd`
B="/scratch/bell/pgollap/34_ZB_native_defects2"
for ((  n = 1;  n <= 312;  n++  ))
do
A=`head -$n $B/scripts/sysAB | tail -1 | cut -f 1`
C=`head -$n $B/scripts/sysDefect | tail -1 | cut -f 1`

cd $B/$A/$C/Neutral
grep "free  energy" OUTCAR | awk '{print $5}' | tail -1 >> $B/opt_def_str/opt_toten

done
