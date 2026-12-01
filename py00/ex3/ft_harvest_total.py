def ft_harvest_total():
    day = [0] * 3
    for i in [0, 1, 2]:
        day[i] = int(input(f"Day {i + 1} harvest: "))
    print(f"Total harvest: {day[0] + day[1] + day[2]}")
