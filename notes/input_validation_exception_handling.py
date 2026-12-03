def exception_handler():
    while True:
            try:
                    x = int(input('Please enter a number:\n'))
                    break
            except ValueError:
                    print('Oops! That was not a valid number. Try again...')

exception_handler()

# this is pretty neat and answers the question I had before around how you would build
# an input validation loop for an integer input variable with Python since it's dynamically
# typed. in C++ you would check for !std::cin to see if the wrong type of variable was
# input. But this is a very nice alternative - attempt a cast and loop if it errors.
# That's pretty much what C++ is doing when you check !std::cin anyway.