def count_day(day, days) -> None:
    if day > days:
        print("Harvest time!")
        return

    print(f"Day {day}")
    count_day(day + 1, days)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    count_day(1, days)
