password="oagjoajgor"

pass_length=len(password)

if pass_length<6:
    print("password is weak") 
elif pass_length<11:
    print("password is strong")
else:
    print("password is very storng")