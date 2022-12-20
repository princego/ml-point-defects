#!/bin/bash
# when the XDATCAR file has just atoms moving, not the cell volume (i.e. ISIF=2 condition)

A=`pwd`
for ((  n = 1;  n <= 2;  n++  ))
	do
	B=`head -$n $A/AB | tail -1 | cut -f 1`
	C=`head -$n $A/site | tail -1 | cut -f 1`
	D=`head -$n $A/impurity | tail -1 | cut -f 1`
	E=`head -$n $A/sysNum | tail -1 | cut -f 1`
	cd $A/$B/$C/$D/

        # script to extract intermediate structures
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
                cat top POSCAR_temp >intStructs/$E-$B-$C-$D-POSCAR$i.vasp
                rm POSCAR_temp

        # Copying all intermediate structures to a directory
        cp $A/$B/$C/$D/intStructs/* /scratch/bell/pgollap/34_ZB_imp_dataset1/dataIntStructs

        # Gathering the file names
        echo $E-$B-$C-$D-POSCAR$i.vasp >> /scratch/bell/pgollap/34_ZB_imp_dataset1/intStructsNames

        done
        rm top
        rm topRemoved

done
