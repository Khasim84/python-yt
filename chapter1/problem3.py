import os
# specify the dirctory
def list_dir(path='chapter'):
    #print each file
    for item in os.listdir(path):
        print(item)

list_dir('.')
