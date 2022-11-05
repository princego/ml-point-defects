#!/bin/bash
# when the XDATCAR file has just atoms moving, not the cell volume (i.e. ISIF=2 condition)

head -7 XDATCAR > top
sed '1,7d' XDATCAR > topRemoved

totalAtoms=`sed -n 7p XDATCAR | tr ' ' '\n' | awk '{ sum+=$1} END {print sum}'`
totalLines=`cat topRemoved | wc -l`
totalStr=`awk "BEGIN {print $totalLines/($totalAtoms+1)}"`
linesPerStr=`awk "BEGIN {print $totalLines/$totalStr}"`

# saves intermediate structures
mkdir intStructs
for ((i=0; i<$totalStr;i++))
do
	begin_line=$(($(($linesPerStr * $i))+1))
	end_line=$(($linesPerStr * $(($i+1))))

	sed -n $begin_line,$(($end_line))p topRemoved > POSCAR_temp
	cat top POSCAR_temp >intStructs/POSCAR$i
	rm POSCAR_temp
done
rm top
rm topRemoved
