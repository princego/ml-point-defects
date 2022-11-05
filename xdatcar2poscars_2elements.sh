#!/bin/bash
# when the XDATCAR file has just atoms moving, not the cell volume (i.e. ISIF=2 condition)
# This scripts works only when you have 2 type of atoms
head -7 XDATCAR > top
sed '1,7d' XDATCAR > topRemoved
numofA=`sed -n 7p XDATCAR | awk '{print $1}'`
numofB=`sed -n 7p XDATCAR | awk '{print $2}'`

totalAtoms=$(($numofA + $numofB))
totalLines=`cat topRemoved | wc -l`
totalStr=`awk "BEGIN {print $totalLines/($totalAtoms+1)}"`
linesPerStr=`awk "BEGIN {print $totalLines/$totalStr}"`

# saves intermediate structures
mkdir intStructs
for ((i=0; i<$totalStr;i++))
do
	begin_line=$(($(($linesPerStr * $i))+1))
	end_line=$(($linesPerStr * $(($i+1))))

	sed -n $begin_line,$(($end_line))p topRemoved > POSCAR
	cat top POSCAR >intStructs/POSCAR$i
	rm POSCAR
done
