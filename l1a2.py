n_file = open('Zfile.txt')
n_file.close()

import os
print('Checking if my files are existing or not')
if os.path.exists('my_files.txt'):
    os.remove('my_files.txt')
else:
    print("The file doesn't exist")

my_file = open('Zfile.txt', 'w')
my_file.write('© yoo your file is removed again i see')
my_file.close()

os.remove('Zcodingal.txt')