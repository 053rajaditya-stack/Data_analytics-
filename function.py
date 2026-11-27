def students_details(**kwargs):
    for key, value in kwargs.items():
        print (key , ":" , value)
        
students_details(name="adarsh",age="18",course="python")        
    