#!/bin/python

import argparse
import numpy as np
import re

#Patrick Williams
#p.williams5@newcastle.ac.uk
#patrick.williams.1396@gmail.com

#AoC 2025 day 2 part 1

def main():
    #Read in the command line arguments
    parser = argparse.ArgumentParser(description='Read input file')
    
    parser.add_argument('-f', '--filename', action='store', type=str, help='The name of the file from which the data on the electrons is read, required', required='true')
        
    #Set filename and num_lines to commandline argument
    filename = parser.parse_args().filename


    #Open input file
    f = open(filename)

    inpt = f.readline().split("\n")[0].split(",")

    #Close file
    f.close()

    invalid_sum = 0
    for brkt in inpt:
        rnge = brkt.split("-")
        strt = int(rnge[0])
        end  = int(rnge[1])
        for i in range(strt, end+1):
            prod_id = str(i)
            invalid = re.match(r"^([0-9]+)\1+$", prod_id)
            if invalid:
                invalid_sum += i
        
    print(invalid_sum)
if __name__ == '__main__':
    main()
