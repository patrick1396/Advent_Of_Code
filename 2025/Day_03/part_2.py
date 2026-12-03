#!/bin/python

import argparse
import numpy as np

#Patrick Williams
#p.williams5@newcastle.ac.uk
#patrick.williams.1396@gmail.com
#AoC 2025 day 3 part 1

def main():
    #Read in the command line arguments
    parser = argparse.ArgumentParser(description='Read input file')
    
    parser.add_argument('-f', '--filename', action='store', type=str, help='The name of the file from which the data on the electrons is read, required', required='true')
    
    parser.add_argument('-n', '--numlines', action='store', type=int, help='The number of lines in the input file, required', required='true')
    
    #Set filename and num_lines to commandline argument
    filename = parser.parse_args().filename
    num_lines = parser.parse_args().numlines


#    print(num_lines)
    #Open input file
    f = open(filename)

    jolt = 0
    
    #Loops and reads in input line by line, lines read in as strings and include a new line at the end
    for i in range(0,num_lines):
        inpt = f.readline().split("\n")[0]
        


        max_pos = -1
        bank_jolt = ""
        for j in range(1,13):
            inpt = inpt[max_pos+1:]
            inpt_len = len(inpt)
            bank_jolt += max(inpt[:inpt_len-(12-j)])
            max_pos = inpt.index(max(inpt[:inpt_len-(12-j)]))
            

        jolt += int(bank_jolt)
        
        # if(max_pos == length):
        #     first = max(inpt[0:max_pos])
        #     second = inpt[max_pos]
            
        # else:
        #     first = inpt[max_pos]
        #     second = max(inpt[max_pos+1:])
            

#        jolt += int(first+second)
        

    
        
    print(jolt)

    #Close file
    f.close()

    
if __name__ == '__main__':
    main()
