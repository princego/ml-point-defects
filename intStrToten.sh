#!/bin/bash

B="/scratch/bell/pgollap/34_ZB_native_defects2"
for ((  n = 1;  n <= 312;  n++  ))
do
        A=`head -$n $B/scripts/sysAB | tail -1 | cut -f 1`
        C=`head -$n $B/scripts/sysDefect | tail -1 | cut -f 1`

        cd $B/$A/$C/Neutral
        grep "free  energy   TOTEN  =" OUTCAR | awk '{print $5}' >> /home/pgollap/34_ZB_ML/intStructsToten
        cd $B
done
