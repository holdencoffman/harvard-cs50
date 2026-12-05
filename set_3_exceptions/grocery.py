def main():
    food_list = []
    while True:
        try:
            food = input().upper()
            food_list.append(food)
        except EOFError:
            print()
            break

    food_list.sort()
    foods_aggregated = {}
    for food in food_list:
        if food not in foods_aggregated:
            foods_aggregated[food] = food_list.count(food)

    for food, count in foods_aggregated.items():
        print(count, food)

if __name__ == '__main__':
    main()