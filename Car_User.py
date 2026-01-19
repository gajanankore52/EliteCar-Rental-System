from car_admin import Admin
from car import Car
from datetime import datetime,timedelta
from prettytable import PrettyTable


table = PrettyTable()
if __name__ == "__main__":
    choice = 0
    a = Admin()
    cust_name = input('Enter Customer name : ')
    while(choice !=5):
        print('\t\t1.View All Car')
        print('\t\t2.Search Car')
        print('\t\t3.Rent Car')
        print('\t\t4.Return Car')
        print('\t\t5.Exit')   
        choice = int(input('Enter your choice : '))

        if choice == 1:
            a.displayAllCar()
        elif choice == 2:
            car_name = input('Enter Car name to search : ')
            a.searchCarName(car_name)
        elif choice == 3:
            car_id = int(input('Which car want to rent : '))
            
            rent_date = datetime(2024,8,10)
            date_only = rent_date.date()
            
            car_status = 0
            
            try:
                with open('Car_details.txt','r') as fp:
                    for car in fp:
                        car = car.split(',')
                        
                        car_rentamt=car[4]
                        if car_status is int(car[-1][0:1]) and car_id == int(car[0]):
                            print(f'{car_id} Car is not Available')
                            break
                        
                        
                        if car_id == int(car[0]):
                            with open('Rent_details.txt','a') as fp:
                                    
                                data = str(car_id)+','+str(car_rentamt)+','+str(date_only)+','+str(cust_name)
                                fp.write(data)
                                fp.write('\n')
                            with open('Car_details.txt','r') as fp:
                                allCars = []
                                Flag = False
                                for car in fp:
                                    car = car.split(',')
                                    if car_id == int(car[0]):
                                        car_status = str(0)
                                        car[-1] = car_status+'\n'
                                        allCars.append(car)
                                        Flag = True
                                    else:
                                        allCars.append(car)
                                    
                                if Flag:
                                    with open('Car_details.txt','w') as fp:
                                        for car in allCars:
                                            car =','.join(car)
                                            fp.write(car)
            except FileNotFoundError:
                print('File is not available')
        elif choice == 4:
            
            try:
                car_id = int(input('Which Car you want return : '))
                
                dt = datetime.now()
                date_only = dt.date()

                flag = False
                with open('Rent_details.txt','r') as fp:
                    remain_cars = []
                    car_details = []
                    for car in fp:
                        car = car.split(',')

                        car_rent_amount = int(car[1])
                        
                        car_bookDate = datetime.strptime(car[2],'%Y-%m-%d').date()
                        car_returnDate = date_only

                        if car_id == int(car[0]):
                            
                            flag = True 
                            with open('Car_details.txt','r') as fp:
                                for car in fp:
                                    car = car.split(',')

                                    if car_id == int(car[0]):
                                        status = str(1)+'\n'
                                        car[-1] = status
                                        car_details.append(car)
                                    else:
                                        car_details.append(car)
                                    
                        else:
                            remain_cars.append(car)    
                    if flag:
                        with open('Rent_details.txt','w') as fp:
                            for car in remain_cars:
                                car =','.join(car)
                                fp.write(car)
                    if flag:
                        with open('Car_details.txt','w') as fp:
                            for car in car_details:
                                car =','.join(car)
                                fp.write(car)
                    
                    if flag:
                        
                        result = car_returnDate - car_bookDate
                        result = int(result.days)
                        
                        Total_amount = result*car_rent_amount
                        print('Your Car rent is : ')
                        table.field_names = ['Car ID', 'Total Amount']

                        table.add_row([car_id,Total_amount])

                        print(table)
                        table.clear_rows()

            except FileNotFoundError:
                print('File is not present')
        elif choice == 5:
            print('-------------End of Program-----------------')
            break
        else:
            print('Invalid Choice')
            print('Please choice below options')