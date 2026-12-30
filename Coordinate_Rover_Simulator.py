import numpy as np 
import time
import sys
import os

grid_size = 10

robot_x = 0
robot_y = 9

location_x = None
location_y = None

os.system('clear' if os.name != 'nt' else 'cls')

sys.stdout.write("\033c")
sys.stdout.flush()

sys.stdout.write("\033[?25l")
sys.stdout.flush()

while location_x is None or location_y is None:
    sys.stdout.write("\033[H\033[J")
    sys.stdout.flush()

    grid = np.zeros((grid_size, grid_size))
    grid[robot_y, robot_x] = 1

    output = ""
    for y_count, row in enumerate(grid):
        row_string = f"{y_count} "
        for cell in row:
            if cell == 1:
                row_string += "\033[44m  \033[0m"
            elif cell == 0:
                row_string += "・"
        output += row_string + "\n"

    output += "  "
    for x in range(grid_size):
        output += f"{x} "
    output += "\n"

    sys.stdout.write(output)
    sys.stdout.flush()

    x_value = input("\nInput the desired x coordinate: ")

    if x_value.isdigit() and int(x_value) in range(grid_size):
        location_x = int(x_value)

    else:
        location_x = None
        location_y = None
        print("\nNot a valid coordinate.")
        time.sleep(1.5)
        continue

    y_value = input("\nInput the desired y coordinate: ")

    if y_value.isdigit() and int(y_value) in range(grid_size):
        location_y = int(y_value)

    else:
        location_y = None
        location_x = None
        print("\nNot a valid coordinate.")
        time.sleep(1.5)
        continue

    if location_x is not None and location_y is not None:
        while robot_x != location_x or robot_y != location_y:
            grid = np.zeros((grid_size, grid_size))
            grid[robot_y, robot_x] = 1
            grid[location_y, location_x] = 2

            sys.stdout.write("\033[H\033[J")
            sys.stdout.flush()

            output = ""
            for y_count, row in enumerate(grid):
                row_string = f"{y_count} "
                for cell in row:
                    if cell == 1:
                        row_string += "\033[44m  \033[0m"
                    elif cell == 2:
                        row_string += "\033[41m  \033[0m"
                    elif cell == 0:
                        row_string += "・"
                output += row_string + "\n"

            output += "  "
            for x in range(grid_size):
                output += f"{x} "
            output += "\n"

            sys.stdout.write(output)
            sys.stdout.flush()

            if location_x > robot_x:  
                    robot_x += 1
                    time.sleep(0.2)

            
            elif location_x < robot_x:
                    robot_x -= 1
                    time.sleep(0.2)

            else:
                pass

            if location_y > robot_y:
                    robot_y += 1
                    time.sleep(0.2)

            elif location_y < robot_y:
                    robot_y -= 1
                    time.sleep(0.2)

            else:
                pass

        if location_x == robot_x and location_y == robot_y:
            grid = np.zeros((grid_size, grid_size))
            robot_x = location_x
            robot_y = location_y
            grid[robot_y, robot_x] = 1

            sys.stdout.write("\033[H\033[J")
            sys.stdout.flush()

            output = ""
            for y_count, row in enumerate(grid):
                row_string = f"{y_count} "
                for cell in row:
                    if cell == 1:
                        row_string += "\033[44m  \033[0m"
                    elif cell == 3:
                        row_string += "\033[41m  \033[0m"
                    elif cell == 0:
                        row_string += "・"
                output += row_string + "\n"

            output += "  "
            for x in range(grid_size):
                output += f"{x} "
            output += "\n"

            sys.stdout.write(output)
            sys.stdout.flush()

            quit = input("\nDo you want to end this pathfinding simulation? (Press any key other than 'n' to continue / Press 'n' to exit): ")

            if quit.lower() == "n":
                break

            else:
                pass

    location_x = None
    location_y = None
    time.sleep(0.1)

os.system('clear' if os.name != 'nt' else 'cls')
