def is_leap_year(year):
    # Write your code here. 
    # Don't change the function name.
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                print(True)
            else:
                print(False)
        else:
            print(True)
    else:
        print(False)
        
is_leap_year(int(input("Which year do you want to check? ")))