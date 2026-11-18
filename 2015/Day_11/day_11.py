#!/bin/python

from string import ascii_lowercase as letters
import argparse
import numpy as np

#Routine to read in info from file for Advent of Code 2015

#Patrick Williams
#patrick.williams.1396@gmail.com
#18/11/2015
rotate = letters[1:]+letters[:1]
letter_increment = dict(zip(letters,rotate))

increasing = []
pairs = []

for i in range(0,len(letters)-2):
    increasing.append(letters[i]+letters[i+1]+letters[i+2])

for i in range(0,len(letters)):
    pairs.append(letters[i]+letters[i])


def password_increment(init_pass, location):
    
    length = len(init_pass)

    position = length-(location)
    
    char = init_pass[position:position+1]
    inc_char = letter_increment[char]

    #If the incremented character is one of the forbidden characters then skip
    if((inc_char == "i")or(inc_char == "l")or(inc_char == "o")):
        inc_char = letter_increment[inc_char]

    #Replace the character with the incremented character
    out_pass = init_pass[:position] + inc_char + init_pass[position+1:]

    if(inc_char == "a"): #If the character has become an a then it used to be a z and we have to "carry the bit" to the next space 
        out_pass = password_increment(out_pass, location+1)

        
    return(out_pass)

def check_password(password):

    check_increasing = False
    for i in increasing:
        if i in password:
            check_increasing = True

    count = 0
    for i in pairs:
        if i in password:
            count+=1

    check_pairs = count>=2

    return(check_increasing and check_pairs)
    

def main():
    #Read in the command line arguments
    parser = argparse.ArgumentParser(description='Read input file')
    
    parser.add_argument('-i', '--password', action='store', type=str, help='Initial password', required='true')
    
    #Set filename and num_lines to commandline argument
    password = parser.parse_args().password

    print(password)

    check=False
    
    while(not check):
        password = password_increment(password, 1)
        check = check_password(password)
        
    print(password)


    
    
if __name__ == '__main__':
    main()
