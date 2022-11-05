#!/bin/bash
rm en
rm enUO
rm merged
rm enDiff

#B=`pwd`
B="/scratch/bell/pgollap/34_ZB_native_defects"
for ((  n = 1;  n <= 312;  n++  ))
do
A=`head -$n $B/scripts/sysAB | tail -1 | cut -f 1`
C=`head -$n $B/scripts/sysDefect | tail -1 | cut -f 1`

cd $B/$A/$C/Neutral
grep "free  energy   TOTEN  =" OUTCAR | awk '{print $5}' | tail -1 >> $B/scripts/en
cd $B

cd $B/$A/$C/NeutralUO
grep "free  energy   TOTEN  =" OUTCAR | awk '{print $5}' | tail -1 >> $B/scripts/enUO
cd $B

done
