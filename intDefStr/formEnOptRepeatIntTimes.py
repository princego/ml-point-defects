#repeats the 312 energies to ~3000 acc to the number of intermediate structures
#need to give number of intermediate structures and corresponding 312 formation energies as a list

f = open('form_en_arich.csv','w')
f.write('form_en_arich\n')
for i in range(len(tot_int_str)):
    for j in range(tot_int_str[i]):
        f.write(str(form_en_arich[i]))
        f.write('\n')
f.close()
