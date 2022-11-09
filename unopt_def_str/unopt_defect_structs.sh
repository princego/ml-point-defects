#!/bin/bash
# This script gathers all the unoptimized defect structures (POSCARs)
#B=`pwd`
B="/scratch/bell/pgollap/34_ZB_native_defects2"
mkdir $B/unopt_def_str
for ((  n = 1;  n <= 312;  n++  ))
do
        A=`head -$n $B/scripts/sysAB | tail -1 | cut -f 1`
        C=`head -$n $B/scripts/sysDefect | tail -1 | cut -f 1`
        D=`head -$n $B/scripts/sysNum | tail -1 | cut -f 1`

        cd $B/$A/$C/NeutralUO
        cp POSCAR $B/unopt_def_str/$D-$A-$C-POSCAR0.vasp
        
        # writes the names of all defect structutres
        echo $D-$A-$C-POSCAR0.vasp >> $B/unopt_def_str/names_unopt_str
done  
