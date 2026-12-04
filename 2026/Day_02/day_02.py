#!/bin/python

import argparse
import numpy as np

#Routine to read in info from file for Advent of Code 2022

#Patrick Williams

def robot_job(waypoints, program):
    distance = 0
    for i in program:
        pos = np.where(waypoints == i)[0][0]
        if(pos==0):
            distance += 6
        else:
            distance += pos
            waypoints = np.roll(waypoints, -pos)
            
    return(distance)

def sort_program(waypoints,program):
    sorted = ""
    waypoints = np.roll(waypoints, -1)
    for i in reversed(waypoints):
        occurance = program.count(i)
        for j in range(0,occurance):
            sorted += i
    return(sorted)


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

    distance = robot_job(waypoints,program)
    print(f"Unsorted distance is {distance}")
    
    program =  sort_program(waypoints,program)
    distance = robot_job(waypoints,program)
    print(f"Sorted distance is {distance}")
    
if __name__ == '__main__':
    main()
