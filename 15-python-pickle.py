# pickle serialize and deserialize data, store and read data
import pickle
from tkinter.scrolledtext import example

#dump load, dump serialize data
l = [10, 20, 30, 40]
file = open("writedata.txt", "wb")      #wb, write binary

pickle.dump(l,file)
file.close()


