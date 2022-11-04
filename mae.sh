#!/bin/bash
tail -4 log | head -3 > dev
awk -F ': ' '{print $1}' dev > name
paste -s -d, name > nametranspose

awk -F ': ' '{print $2}' dev > val
paste -s -d, val > valtranspose

cat nametranspose valtranspose > mae.csv

rm dev name nametranspose val valtranspose
