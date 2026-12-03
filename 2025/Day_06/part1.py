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

    problems = []
    #Loops and reads in input line by line, lines read in as strings and include a new line at the end
    for i in range(0,num_lines):
        inpt = f.readline().split("\n")[0].split()
        problems.append(inpt)

    #Close file
    f.close()

    total = 0
    for i in range(0,len(problems[0])):
        if(problems[num_lines-1][i] == "+"):
            answer = 0
            for j in range(0,num_lines-1):
                answer += int(problems[j][i])
        
        elif(problems[num_lines-1][i] == "*"):
            answer = 1
            for j in range(0,num_lines-1):
                answer *= int(problems[j][i])

#        print(answer)
        total += answer
    print(total)
    
if __name__ == '__main__':
    main()
