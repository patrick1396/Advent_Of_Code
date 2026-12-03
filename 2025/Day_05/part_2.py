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

    old = []
    count = 0
    while True:
        pair = []
        inpt = f.readline().split("\n")[0]
        if (inpt==""):
            break
        inpt=inpt.split("-")
        pair.append(int(inpt[0]))
        pair.append(int(inpt[1]))
        old.append(pair)

    #Close file
    f.close()
    new = []
    for i in old:
        if(i[0] == -1 and i[1] == -1):
            continue

        current = list(i)
        i[0] = -1
        i[1] = -1

        change = True

        while change:
            change = False
            for j in old:
                if (j[0]>current[0] and j[1]<current[1]):
                    change = True
                    old.remove(j)
                elif ((j[0]>current[0] and j[0]<=current[1]) and j[1]>current[1]):
                    change = True
                    current[1] = j[1]
                    j[0] = -1
                    j[1] = -1
                elif (j[0]<current[0] and (j[1]>=current[0] and j[1]<current[1])):
                    change = True
                    current[0] = j[0]
                    j[0] = -1
                    j[1] = -1

            
                    
        new.append(current)
        
    print(new)
    date_range = 0
    for i in new:
        date_range += i[1]-i[0]+1

    print(date_range)
if __name__ == '__main__':
    main()
