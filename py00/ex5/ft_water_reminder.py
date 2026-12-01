def ft_water_reminder():
    water = int(input("Days since last watering: "))
    print(f"{"Water the plants!" if water > 2 else "Plants are fine"}")