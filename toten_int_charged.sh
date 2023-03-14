#!/bin/bash

A='/depot/amannodi/data/Prince_calcs/34_ZB_imp_charged/minus1'
for ((  n = 1;  n <= 785;  n++  ))
        do
        B=`head -$n $A/sys1_available | tail -1 | cut -f 1`
        C=`head -$n $A/sys2_available | tail -1 | cut -f 1`
        D=`head -$n $A/sys3_available | tail -1 | cut -f 1`
        cd $A/$B/$C/$D/Charged-1
	grep "free  energy" OUTCAR | awk '{print $5}' >> $A/toten.csv
	cd $A
	done
