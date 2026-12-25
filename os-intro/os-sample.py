import os
'''if(not os.path.exists):
    os.mkdir("data")'''
for i in range(0,20):
    os.rename(f"data/day {i+1}",f"data/tutorial {i+1}")
    print(os.system("date"))


