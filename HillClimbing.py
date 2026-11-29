
def function(x):
    return -(x - 5) ** 2 + 25


def hill_climbing(start):

    current = start

    while True:

        print("Current:", current,
              "Value:", function(current))

        left = current - 1
        right = current + 1

        if function(left) > function(current):
            current = left

        elif function(right) > function(current):
            current = right

        else:
            break

    print("\nMaximum found!")
    print("X =", current)
    print("Maximum value =", function(current))


start = 0

hill_climbing(start)
