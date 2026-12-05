def gather_input():
    while True:
        try:
            base = input('Fraction: ').split('/')
            num1 = int(base[0])
            num2 = int(base[1])
            if num1 < 0 or num2 <= 0 or num1 > num2:
                raise ValueError
            result = round((num1 / num2) * 100)
            return result
        except ValueError:
            continue
        except IndexError:
            continue
        except ZeroDivisionError:
            continue

def handle_result(result):
    if result <= 1:
        print('E')
    elif result < 99:
        print(result, '%', sep='')
    else:
        print('F')

def main():
    result = gather_input()
    handle_result(result)

if __name__ == '__main__':
    main()