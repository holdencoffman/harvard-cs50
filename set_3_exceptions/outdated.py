def main():
    months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

    while True:
        try:
            response = input('Date: ')
            if response[0].isalpha():
                if ',' not in response:
                    raise IndexError
                response_list = response.replace(',', '').split(' ')
                month = int(months.index(response_list[0]) + 1)
                day = int(response_list[1])
                year = int(response_list[2])
            else:
                response_list = response.split('/')
                month = int(response_list[0])
                day = int(response_list[1])
                year = int(response_list[2])
            if month not in range(1, 13) or day not in range (1, 32) or year <= 0:
                raise ValueError
            break
        except IndexError:
            continue
        except ValueError:
            continue

    print(f'{year:04d}-{month:02d}-{day:02d}')

if __name__ == '__main__':
    main()