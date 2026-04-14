import sys
import subprocess
import string
import os
import random
import pexpect
import time

    


txt_file = open(sys.argv[1], 'r')
file_lines = txt_file.readlines()

count = 1

for users in file_lines:
    random_nr = str(random.randint(0,9)) + str(random.randint(0,9)) + str(random.randint(0,9))
    unwanted_a = 'ä'
    unwanted_aa = 'å'
    unwanted_o = 'ö'
    unwanted = "'"

    for i in unwanted:
            users = users.replace(i, '')
            
    if unwanted_a in users:
        users = users.replace(unwanted_a, 'a')
    elif unwanted_aa in users:
        users = users.replace(unwanted_aa, 'a')
    elif unwanted_o in users:
        users = users.replace(unwanted_o, 'o')


#---------------------------------#
    user1 = users.strip().replace(' ','')
    
#---------------------------------#
    if len(users) == len(users.encode()) and user1.isalpha():      #Filtrer alphabet som inte är eng och sedan isalpha som filterar om det är ascii eller ej.

        user = users
            
        user = user.split()
        
        if len(user) == 1:    
            username = user[0][0:3].lower() + user[0][-2:].lower() + random_nr

        elif len(user) >= 2:      
            if user1.isalpha():
                username = user[0][0:3].lower() + user[1][0:2].lower() + random_nr
            else:
                username = user[0][0:3].lower() + user[-1][0:2].lower() + random_nr
                    
#---------------------------------#
    else:
        username = ''.join(random.choice(string.ascii_letters.lower()) for i in range(5)) + random_nr
        
    cmd_check = pexpect.spawn("cat /etc/passwd")  # Här kollar vi om användaren finns
                                                  #om ja så skapar vi random användarnamn
    if cmd_check.expect([username, pexpect.EOF]) == 0:
        username = ''.join(random.choice(string.ascii_letters.lower()) for i in range(5)) + random_nr
       
    password = ''.join(random.choice(string.ascii_letters + string.digits) for i in range(8))
    
    if count % 2 != 0:
        terminal = os.popen("useradd -m -d /home1/" + username + " -p $(openssl passwd -1 " + password + ") " + username)
        
        print("\nUser created in home1: " + username + "\nWith password: " + password)
        count += 1
    else: 
        terminal = os.popen("useradd -m -d /home2/" + username + " -p $(openssl passwd -1 " + password + ") " + username)
        print("\nUser created in home2: " + username + "\nWith password: " + password)
        count += 1
    time.sleep(1)  
    terminal = os.popen("usermod --home /home/" + username + " " + username)
    time.sleep(1) 
    terminal = os.popen("usermod -s /bin/bash " + username)

time.sleep(1) 
terminal = os.popen("make -C /var/yp").read()
    
    




    

    ## scp ivast668@ssh.edu.liu.se:/home/ivast668/TDDI41/Lab4.py /home 
