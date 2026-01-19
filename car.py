class Car:

    def __init__(self,cid,c_no,car_name,model_no,rent_amt,status):

        self.car_id = cid
        self.car_number = c_no
        self.car_name = car_name
        self.model_number = model_no
        self.rent_amount = rent_amt
        self.status = status
    
    def __str__(self):

        car_details = str(self.car_id)+','+str(self.car_number)+','+str(self.car_name)+\
                      ','+str(self.model_number)+','+ str(self.rent_amount)+','+str(self.status)
        return car_details
