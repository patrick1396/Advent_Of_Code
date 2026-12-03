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

    parser.add_argument('-c', '--numcols', action='store', type=int, help='The number of columns in the input file, required', required='true')
    
    #Set filename and num_lines to commandline argument
    filename = parser.parse_args().filename
    num_lines = parser.parse_args().numlines
    num_cols = parser.parse_args().numcols

    #Open input file
    f = open(filename)

    #Loops and reads in input line by line, lines read in as strings and include a new line at the end

    total = 0
    new = True
    for i in range(0,num_lines):
        inpt = f.readline().split("\n")[0]

        if (len(inpt.split()) == 0):
            new = True
            total += answer
            continue
        
        if new:
            op = inpt[num_cols-1]
            if(op == "+"):
                answer = 0
            elif(op == "*"):
                answer = 1
                
            inpt = inpt[0:num_cols-1]
            new = False

        if(op == "+"):
            answer += int(inpt)
        elif(op == "*"):
            answer *= int(inpt) 
            
        
        #problems.append(inpt)

    #Close file
    f.close()


    print(total)
    
if __name__ == '__main__':
    main()
