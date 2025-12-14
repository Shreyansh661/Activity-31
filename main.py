def total_cal(bill,tip_percent):
    print((1+tip_percent/100)*bill)
bill = int(input("Enter the cost of the bill:"))
tip_percect = int(input("Enter the tip percent (20,30,50):"))
total_cal(bill,tip_percect)