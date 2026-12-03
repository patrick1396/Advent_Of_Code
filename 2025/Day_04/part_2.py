#!/bin/python

import argparse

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


    print(num_lines)
    #Open input file
    f = open(filename)

    paper = []
    
    #Loops and reads in input line by line, lines read in as strings and include a new line at the end
    for i in range(0,num_lines):
        inpt = f.readline().split("\n")[0]
        paper.append("."+ inpt+".")
        #        print(input)
        
    #Close file
    f.close()

    length = len(paper[0])
    buf = ""

    for i in range(0,length):
        buf += "."

#    paper.insert(0,buf)
#    paper.append(buf)

    stuck=False
    total = 0
    while not stuck:
        stock = []
        stock.append(buf)
        for i in range(0,num_lines):        
            stock.append(paper[i])
        stock.append(buf)


        paper = []
        change = 0
        for i in range(1,num_lines+1):
            row = stock[i]
            for j in range(1,length-1):
                hold = ""
                num = 0
                if(stock[i][j] == "@"):
                    hold += stock[i-1][j+1]
                    hold += stock[i][j+1]
                    hold += stock[i+1][j+1]
                    hold += stock[i-1][j]
                    hold += stock[i+1][j]
                    hold += stock[i-1][j-1]
                    hold += stock[i][j-1]
                    hold += stock[i+1][j-1]
                    if(hold.count("@") <4):
                        num+=1
                        #print(i,j)
                        row = row[0:j] + "!" + row[j+1:length+1]

                    total += num
                    change +=num
                    # print(num)
                    # if(num==0):
                    #     stuck = True
                    # else:
                    #     total += num
            
            paper.append(row)
        if(change==0):
            stuck = True
        
        
#    print(paper)
    #for i in range(0,num_lines):
        #print(paper[i])
    print(total)
    
if __name__ == '__main__':
    main()
