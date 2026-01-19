
import subprocess

if __name__ == '__main__':
    
    val=0
    choice = 0
    
    while(val != 2 ):
        print("Which account you want to login..?")
    
        print('\t\t1.Admin')
        print('\t\t2.User')

                     
        choice = int(input('Enter your choice : '))
        if choice == 1:
            subprocess.run(["python", "main.py"])
            break
        elif choice == 2 :
            subprocess.run(["python", "Car_User.py"])
            break
        val+=1
        if val == 3:
            break
        
