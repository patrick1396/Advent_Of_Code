#!/bin/python

import argparse
import numpy as np


#Patrick Williams
#patrick.williams.1396@gmail.com


def main():
    #Read in the command line arguments
    parser = argparse.ArgumentParser(description='Read input file')
    
    parser.add_argument('-f', '--filename', action='store', type=str, help='The name of the file from which the tree map is read, required', required='true')
    
    parser.add_argument('-n', '--numlines', action='store', type=int, help='The number of lines in the input file, required', required='true')
    
    #Set filename and num_lines to commandline argument
    filename = parser.parse_args().filename
    num_lines = parser.parse_args().numlines


    tree_map = np.empty([num_lines,num_lines], dtype=str)

    #Open input file
    f = open(filename)

    #Loops and reads in input line by line, lines read in as strings and include a new line at the end
    for i in range(0,num_lines):
        input = f.readline().split("\n")[0]
        for j in range(0,num_lines):
            tree_map[i][j] = input[j]

    #Close file
    f.close()

    num_squares = 0
    for i in range(0,num_lines-1):
        for j in range(0,num_lines-1):
            if (tree_map[i][j] == "#"):
                for k in range(i, j+i+1):
                    for l in range(j+1, num_lines):
                        if((i+(l-j)<num_lines) and (j-(k-i)<num_lines) and (k+(l-j)<num_lines) and (l-(k-i)<num_lines)):
                        # if(tree_map[k][l] =="#"):
                            # print(j,i)
                            # print(l,k)
                            # print(j-(k-i),i+(l-j))
                            # print(l-(k-i),k+(l-j))
                            # print()
                            
                            if((tree_map[k][l] == "#") and (tree_map[i+(l-j)][j-(k-i)]=="#") and (tree_map[k+(l-j)][l-(k-i)]=="#")):
                                num_squares += 1

    print(num_squares)
if __name__ == '__main__':
    main()
