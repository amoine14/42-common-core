def ft_plant_age():
    age = input("Enter plant age in days: ")
    if(int(age) > 60):
        print("Plant is ready to harvest!")
    else:
        print("Plant need more time to grow.")