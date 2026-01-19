from car import Car
from car_admin import Admin

import getpass



if __name__ == "__main__":

    choice = 0
    cnt = 0
    a = Admin()
    username = 'Admin'
    password = 'Admin'
    Flag = False
    while True:
        print('Please Enter Admin Credentials : ')

        user_name = input('Enter Username : ')
        pass_word = getpass.getpass("Enter your password : ")
        if username == user_name and password == pass_word :

            print('Login Succesfully....')

            while(choice != 6):
                print('\t\t1.Add Car')
                print('\t\t2.Display All Car')
                print('\t\t3.Update Car Details')
                print('\t\t4.Delete Car Details')
                print('\t\t5.Search Car')
                print('\t\t6.Exit')
                choice = int(input('Enter your choice : '))
                
                if choice == 1:
                    car_id = int(input('Enter Car ID : '))
                    car_number = input('Enter Car Number: ')
                    car_name = input('Enter Car Name : ')
                    model_number = input('Enter Model No : ')
                    rent_amount = int(input('Enter Car Amount : '))
                    status = input('Enter Car Status : ')

                    c = Car(car_id,car_number,car_name,model_number,rent_amount,status)
                    a.addCar(c)

                elif choice == 2:
                    a.displayAllCar()

                elif choice == 3:
                    car_id = int(input('Enter Car ID to update : '))
                    a.updateCarDetails(car_id)
                
                elif choice == 4:
                    car_id = int(input('Enter car id to delete : '))
                    a.deleteCarDetails(car_id)
                elif choice == 5:
                    car_id = int(input('Enter Car id to search : '))
                    a.searchCarID(car_id)
                elif choice == 6:
                    print('-------------End of Program-----------------')
                    Flag = True
                    break
                else:
                    print('Invalid choice')
                    print('Please choice below options')
        if Flag:
            break
        
        else:
            print('The Username or Passowrd you entered are incorrect')
            cnt +=1
            if cnt == 1:
                print('Try your login credentials one more time')

            if cnt == 2:
                
                break
            
