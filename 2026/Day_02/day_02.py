#!/bin/python

import argparse
import numpy as np

#Routine to read in info from file for Advent of Code 2022

#Patrick Williams
def main():

    waypoints = np.array(["r","o","y","g","b","v"])
    
    #Read in the command line arguments
    parser = argparse.ArgumentParser(description='Read input file')
    
    parser.add_argument('-f', '--filename', action='store', type=str, help='The name of the file from which the program is read, required', required='true')
        
    #Set filename and num_lines to commandline argument
    filename = parser.parse_args().filename

    #Open input file
    f = open(filename)

    program = f.readline().split("\n")[0]

    #Close file
    f.close()
    distance = 0
    for i in program:
        pos = np.where(waypoints == i)[0][0]
        if(pos==0):
            distance += 6
        else:
            distance += pos
            waypoints = np.roll(waypoints, -pos)
        
    print(distance)

                         
    
if __name__ == '__main__':
    main()
