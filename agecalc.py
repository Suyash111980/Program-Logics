import datetime as d

today=d.datetime.now()

# future_date=today+d.timedelta(days=10)
# print(future_date)


# birthyear=int(input("Enter your birth year"))

# age=today.year-birthyear

# print("Your age is : ",age)



mfg=d.date(2026,12,1)

expiry=mfg+d.timedelta(days=36)
print(expiry.strftime("%d-%m-%y"))