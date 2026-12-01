#!/bin/python

import argparse
import numpy as np
import statistics as st

#Routine to read in info from file for Advent of Code 2022

#Patrick Williams
#p.williams5@newcastle.ac.uk
#patrick.williams.1396@gmail.com
#30/11/2022

def remove_item(in_list,item):
    return_list = [i for i in in_list if i != item]
    return(return_list)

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
    id_list = []
    
    #Loops and reads in input line by line, lines read in as strings and include a new line at the end
    for i in range(0,num_lines):
        input = f.readline().split("\n")[0]
        id_list.append(int(input))

    #Close file
    f.close()

    reduced_list = id_list.copy()
    id_check = 1
    for i in range(0,3):
        item = st.mode(reduced_list)
        id_check *= item
        reduced_list = remove_item(reduced_list, item)
        
    print(id_check)

    
if __name__ == '__main__':
    main()
