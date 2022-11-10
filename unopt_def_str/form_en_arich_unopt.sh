#!/bin/bash
# calculate unoptimized formation energies from total energies differences and optimized formation energy
paste unopt_toten_spe opt_toten form_en_arich_opt > energies_tmp
awk '{print $1-$2+$3}' energies_tmp > form_en_arich_unopt
rm energies_tmp
