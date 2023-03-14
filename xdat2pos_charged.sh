#!/bin/bash
# when the XDATCAR file has just atoms moving, not the cell volume (i.e. ISIF=2 condition)

A='/depot/amannodi/data/Prince_calcs/34_ZB_imp_charged/minus1'
mkdir $A/intStructs

for ((  n = 1;  n <= 765;  n++  ))
	do
	B=`head -$n $A/sys1_available | tail -1 | cut -f 1`
	C=`head -$n $A/sys2_available | tail -1 | cut -f 1`
	D=`head -$n $A/sys3_available | tail -1 | cut -f 1`
	E=`head -$n $A/sysNum | tail -1 | cut -f 1`
	cd $A/$B/$C/$D/Charged-1

        # script to extract intermediate structures
        head -7 XDATCAR > top
        sed '1,7d' XDATCAR > topRemoved

        totalAtoms=`sed -n 7p XDATCAR | tr ' ' '\n' | awk '{ sum+=$1} END {print sum}'`
        totalLines=`cat topRemoved | wc -l`
        totalStr=`awk "BEGIN {print $totalLines/($totalAtoms+1)}"`
        linesPerStr=`awk "BEGIN {print $totalLines/$totalStr}"`
	
	# saves frequency count
	echo $totalStr >> $A/int_freq.csv
	
        # saves intermediate structures
        mkdir intStructs
        for ((i=0; i<$totalStr;i++))
                do
                begin_line=$(($(($linesPerStr * $i))+1))
                end_line=$(($linesPerStr * $(($i+1))))

                sed -n $begin_line,$(($end_line))p topRemoved > POSCAR_temp
                cat top POSCAR_temp >intStructs/$E-$B-$C-$D-Charged-1-POSCAR$i.vasp
                rm POSCAR_temp

        # Copying all intermediate structures to a directory
        cp $A/$B/$C/$D/Charged-1/intStructs/* $A/intStructs

        # Gathering the file names
        echo $E-$B-$C-$D-Charged-1-POSCAR$i.vasp >> $A/intStructsNames.csv

        done
        rm top
        rm topRemoved

done
