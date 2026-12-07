def main():
    response = input('Fraction: ')
    percentage = convert(response)
    print(gauge(percentage))

def convert(response):
    while True:
        try:
            base = response.split('/')
            num1 = int(base[0])
            num2 = int(base[1])
            if num1 > num2 or num1 < 0 or num2 < 0:
                raise ValueError
            result = round((num1 / num2) * 100)
            return result
        except ValueError:
            continue
        except IndexError:
            continue
        except ZeroDivisionError:
            continue

def gauge(percentage):
    if percentage <= 1:
        return 'E'
    elif percentage < 99:
        return percentage + '%'
    else:
        return 'F'

if __name__ == '__main__':
    main()