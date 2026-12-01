#!/bin/python

import argparse
import numpy as np

#Routine to read in info from file for Advent of Code 2022

#Patrick Williams
#p.williams5@newcastle.ac.uk
#patrick.williams.1396@gmail.com
#30/11/2022


def main():
    #Read in the command line arguments
    parser = argparse.ArgumentParser(description='Read input file')
    
    parser.add_argument('-f', '--filename', action='store', type=str, help='The name of the file from which the data on the electrons is read, required', required='true')
    
    parser.add_argument('-n', '--numlines', action='store', type=int, help='The number of lines in the input file, required', required='true')
    
    #Set filename and num_lines to commandline argument
    filename = parser.parse_args().filename
    num_lines = parser.parse_args().numlines


    #Open input file
    f = open(filename)
    id_list = {}
    
    #Loops and reads in input line by line, lines read in as strings and include a new line at the end
    for i in range(0,num_lines):
        input = int(f.readline().split("\n")[0])

        if(input in id_list):
            id_list[input] += 1
        else:
            id_list[input] = 1

    #Close file
    f.close()

    id_list = {k: v for k, v in sorted(id_list.items(), key=lambda item: item[1])}
    
    mode_list = np.array(list(id_list.keys())[len(id_list)-3:])
    mode_prod = np.prod(mode_list)
    
    anti_list = np.array(list(id_list.keys())[:3])
    anti_prod = np.prod(anti_list)
    
    print(f"Product of the 3 most common ids is {mode_prod}")
    print(f"Product of the 3 least common ids is {anti_prod}")
    
if __name__ == '__main__':
    main()
