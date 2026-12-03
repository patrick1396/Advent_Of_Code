#!/bin/python

import argparse
import numpy as np


#Patrick Williams
#p.williams5@newcastle.ac.uk
#patrick.williams.1396@gmail.com

#Advent of Code 2025 Day 1 part 1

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

    dial = 50
    zero_count = 0
    
    #Loops and reads in input line by line, lines read in as strings and include a new line at the end
    for i in range(0,num_lines):
        inpt = f.readline().split("\n")[0]
        direction = inpt[0]
        number = int(inpt[1:])


        if(direction == "R"):
            dial += number
            
        elif(direction == "L"):
            dial -= number

        dial = dial%100

        if(dial == 0):
            zero_count += 1
            
        

    print(zero_count)
    #Close file
    f.close()

    
if __name__ == '__main__':
    main()
