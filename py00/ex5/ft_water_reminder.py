def ft_water_reminder() -> None:
    water = int(input("Days since last watering: "))
    print("Water the plants!" if water > 2 else "Plants are fine")
