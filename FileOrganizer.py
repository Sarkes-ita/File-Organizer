import os
import shutil

path = input("Enter Path: ")
files = os.listdir(path)

for file in files:
    filename, extension = os.path.splitext(file)

    if extension == "":
        continue

    
    if not os.path.exists(path + "/" + extension):
        os.mkdir(path + "/" + extension)

    condition = True
    i = 0

    while condition:

        if i == 0:
            new_name = filename + extension
        else:
            new_name = filename + str(i) + extension

        if os.path.exists(path + "/" + extension + "/" + new_name):
            i += 1
        else:
            shutil.move(path + "/" + file,path + "/" + extension + "/" + new_name)
            condition = False