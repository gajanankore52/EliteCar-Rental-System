from car import Car
from prettytable import PrettyTable


table = PrettyTable()
class Admin:
    
    def addCar(self,c):
        
        with open('Car_details.txt','a') as fp:
            fp.write(str(c))
            fp.write('\n')
    
    def displayAllCar(self):
                        
        try:
            global table
            with open('Car_details.txt','r') as fp:
                # data = fp.read()
                table.field_names = ['Car ID', 'Car Number', 'Car Name', 'Model Number', 'Rent Amount','Car Status']  # Set the headers
                for car_deatils in fp:
                    car_deatils = car_deatils.replace("\n", "")
                    # car_deatils = ','.join(car_deatils)
                    car_deatils = car_deatils.split(',')
                    table.add_row(car_deatils)
            print(table)
            table.clear_rows()

        except FileNotFoundError:
            print('File Not Present')

    def updateCarDetails(self,car_id):
        try:
            with open('Car_details.txt','r') as fp:
                car_details = []
                car_number = input('Enter New car number : ')
                car_name = input('Enter New Car Name : ')
                car_model = input('Enter new car model : ')
                rent_amt = int(input('Enter car rent : '))
                status = input('Enter car status : ')
                Flag = False
            
                for car in fp:
                    car = car.split(',')
                    if car_id == int(car[0]):
                        c = Car(car_id,car_number,car_name,car_model,rent_amt,status)
                        car_details.append([str(c)+'\n'])
                        Flag = True
                    else:
                        car_details.append(car)
            if Flag:
                with open('Car_details.txt','w') as fp:
                    for car in car_details:
                        car =','.join(car)
                        fp.write(car)
            else:
                print('Record not found')
        except FileNotFoundError:
            print('File is not present')

    def deleteCarDetails(self,car_id):
        try:
            with open('Car_details.txt','r') as fp:
                allCaretails = []
                Flag = False

                for car in fp:
                    car = car.split(',')
                    if car_id != int(car[0]):
                        allCaretails.append(car)
                    else:
                        Flag = True
                

            if Flag:
                with open('Car_details.txt','w') as fp:
                    for car in allCaretails:
                        car = ','.join(car)
                        fp.write(car)
            if Flag:
                print(f'Details of {car_id} is deleted')
            else:
                print('Record Not found')
            
        except FileNotFoundError:
            print('File is not present')
    
    def searchCarID(self,car_id):
        try:
            global table
            with open('Car_details.txt','r') as fp:
                for car in fp:
                    car = car.split(',')
                    if car_id == int(car[0]):
                        print('Car is Available')
                        car = ','.join(car)
                        car = car.replace("\n", "")
                        car = car.split(',')
                        table.add_row(car)
                        
                        print(table)
                        table.clear_rows()
                        break
                else:
                    print('Car is not available')
        except FileNotFoundError:
            print('File is not present')

    def searchCarName(self,car_name):
        try:
            with open('Car_details.txt','r') as fp:
                for car in fp:
                    car = car.split(',')
                    if car_name == car[2]:
                        print('Car is Available')
                        car = ','.join(car)
                        car = car.replace("\n", "")
                        car = car.split(',')
                        table.add_row(car)
                        
                        print(table)
                        table.clear_rows()
                        break
                else:
                    print('Car is not available')
        except FileNotFoundError:
            print('File is not present')