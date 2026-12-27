#!/bin/bash

# awk is used for used for finding scanning patterns
# -F is Set what separates the data fields
# -v Set a variable to be used in the script
# -f Use a file as the source of the awk program
# {'print $1'} Prints the first column.

awk -F";" 'NR > 1{print $1}' username.csv


