#!/bin/python

import re
import argparse
import numpy as np


#Patrick Williams
#patrick.williams.1396@gmail.com
#19/11/2015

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

    total = 0
    red_total = 0
    #Loops and reads in input line by line, lines read in as strings and include a new line at the end
    for i in range(0,num_lines):
        input = f.readline().split("\n")[0]
        nums = re.findall(r'-?\d+', input)

        sum = 0
        for j in nums:
            sum += int(j)
        total+=sum

        red_input = re.sub(r"{.*?red.*?}","{}",input)
        red = re.findall(r"{.*?red.*?}",input)
        for j in red:
            print(j)

        
        nums = re.findall(r'-?\d+', red_input)
        red_sum = 0
        for j in nums:
            red_sum += int(j)
        red_total+=red_sum
        
    #Close file
    f.close()

    print(total)
    print(red_total)
    
if __name__ == '__main__':
    main()
