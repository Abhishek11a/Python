import os


def Demo():
    print("PID is: ",os.getpid())   #PID=Process ID


print("Parents PID is: ",os.getpid()) #PPID =Parent Process ID

Demo()