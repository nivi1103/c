# import os 
# p=os.getcwd()
# print(p)
# if not os.path.exists('TempDir'):
#     os.mkdir('TemDir')
# os.chdir('D:/')
# print(os.getcwd())

# condition 1: print 3 line on step by step *
# for i in range(1,4)
    # print("*" *i)
    
# condition 2: take name by user 

# import numpy as np
# print(np.__version__)

# bargrafh
a=[1,4,6]
col=len(a)
row=max(a)
for i in range(row):
    for j in a:
     if row-j<=i:
        print('* ' ,end='')
     else:
         print('  ',end='')
    print()