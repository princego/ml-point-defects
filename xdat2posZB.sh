#!/bin/bash
# when the XDATCAR file has just atoms moving, not the cell volume (i.e. ISIF=2 condition)
#B=`pwd`
B="/scratch/bell/pgollap/34_ZB_native_defects2"
for ((  n = 13;  n <= 312;  n++  ))
do
A=`head -$n $B/scripts/sysAB | tail -1 | cut -f 1`
C=`head -$n $B/scripts/sysDefect | tail -1 | cut -f 1`
D=`head -$n $B/scripts/sysNum | tail -1 | cut -f 1`

cd $B/$A/$C/Neutral

#script to extract intermediate structures
head -7 XDATCAR > top
sed '1,7d' XDATCAR > topRemoved

totalAtoms=`sed -n 7p XDATCAR | tr ' ' '\n' | awk '{ sum+=$1} END {print sum}'`
totalLines=`cat topRemoved | wc -l`
totalStr=`awk "BEGIN {print $totalLines/($totalAtoms+1)}"`
linesPerStr=`awk "BEGIN {print $totalLines/$totalStr}"`

	## saves intermediate structures
mkdir intStructs
for ((i=0; i<$totalStr;i++))
do
	begin_line=$(($(($linesPerStr * $i))+1))
	end_line=$(($linesPerStr * $(($i+1))))

	sed -n $begin_line,$(($end_line))p topRemoved > POSCAR_temp
	cat top POSCAR_temp >intStructs/$D-$A-$C-POSCAR$i.vasp
	rm POSCAR_temp
done
rm top
rm topRemoved

done
