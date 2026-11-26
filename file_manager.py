from pathlib import Path
import os
def readfileandfolder():
     path = Path('') #blank prewsent  in current file
     item = list (path.rglob('*'))
     for i,items in enumerate(item):
         print(f"{i+1}  : {items} ")



def createfile():
    try:
        readfileandfolder()
        name = input("plese tell yor file name : ")
        p= Path(name)
        if not p. exists():
            with open(p,"w")as fs :
                data = input ("what you want to write in this file :- ")
                fs.write(data)
            print(F"FILE CREATED SUCCESSFULLY")
        else:
            print("This file alrady exit")
            

    except Exception as err:
        print(f"An error occurd as {err}")

def readfile():
    try:

        readfileandfolder()
        name = input ("Which file you want to read:  ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, 'r') as fs:
                data = fs.read()
                print(data)

            print("Read successfully")
        else:
            print("The file does not exit ")
    except Exception as err:
        print(f"An error occured as {err}")


def updatefile():
    try:

        readfileandfolder()
        name = input("Which file want to update : ")
        p=Path(name)
        if p.exists() and p.is_file():
            print("press 1 for change the file  ")
            print("press 2 for overwriting  the file ")
            print("press 3 for appending some content in your file ")

            res = int(input("tell your response: "))

            if res == 1:
                name2 = input("Tell you new file name :-")
                p2 = Path(name2)
                p.rename(p2)

            if res == 2:
                with open(p, 'w') as fs:
                    data = input("Tell what you want write this is overwrite the data :-  ") 
                    fs.write(data)

            if res == 3:
                    with open(p, 'a') as fs:
                        data = input("Tell what you want write this is overwrite the data :-  ") 
                        fs.write(" "+data)

    except Exception as err:
        print(f"an error ocurd as {err}")

def deletefile():
    try:
        readfileandfolder()
        name = input ("which file want to delete ")
        p=Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print ("file remove succesfully")
        else :
            print("No such file exit ")
    except Exception as err :
        print (f" an error ocurd as {err}")




print("press 1 for creating file :")
print("press 2 for read file :")
print("press 3 for updating file :")
print("press 4 for deletion  file :")

check=int(input("please tell your choise :- "))

if check == 1:
    createfile()

if check == 2:
    readfile() 

if check == 3:
    updatefile()

if check ==4:
    deletefile()


