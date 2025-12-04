import matplotlib.pyplot as plt
from main_class import SpringedObject
import sys
import pygame
import time

sys.path.append(r"C:\Users\dell\OneDrive\Desktop\projects\useful_functions")

import tools    # this works anyway


class Square:
    def __init__(self, window_width: int, window_height: int, relative_width: float, relative_height: float,
                 relative_core: tuple[float, float]):
        """
        takes in relative coordinates (taking width as 1 and height as 1) and calculate necessary parameters for
        pygame draw.rect

        :param window_width: Width of window
        :param window_height: Height of window
        :param relative_width: Width of the rectangle as a fraction of the window's width
        :param relative_height: Height of the rectangle as a fraction of the window's Height
        :param relative_core: Position of the center of the rectangle relative to the width and height of the window
        """
        self.window_width = window_width
        self.window_height = window_height
        self.width = window_width * relative_width
        self.height = window_height * relative_height
        self.left_top_corner = (
                                relative_core[0]*window_width - self.width/2,
                                relative_core[1]*window_height - self.height/2
                                )

    def update_position(self, relative_core: tuple[float, float]):
        self.left_top_corner = (
            relative_core[0] * self.window_width - self.width / 2,
            relative_core[1] * self.window_height - self.height / 2
        )


def graph_motion(_spring_obj: SpringedObject, _titles):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(_spring_obj.distance_list, _spring_obj.velocity_list)
    tools.decorate_graph(_titles[0], _titles[1], fig, ax)
    plt.show()


def graphical_simulation( _timestep, _spring_obj: SpringedObject):
    WIDTH, HEIGHT = 1000, 600
    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Spring Simulation")
    BACKGROUND_GRAY = (14, 14, 14)
    LIGHTER_GRAY = (49, 49, 49)
    SQUARE_BLUE = (41, 124, 190)

    cube_position = 0.9

    pole = Square(WIDTH, HEIGHT, 0.02, 0.6, (0.5, 0.7))
    main_cube = Square(WIDTH, HEIGHT, 0.1, 0.1, (cube_position, 0.7))

    run = True
    clock = pygame.time.Clock()

    while run:
        clock.tick(1/_timestep)

        _spring_obj.next_iter(_timestep)
        cube_position = tools.map_value((-1, 1), (0.1, 0.9), _spring_obj.distance)
        main_cube.update_position((cube_position, 0.7))

        WIN.fill(BACKGROUND_GRAY)
        pygame.draw.rect(WIN, LIGHTER_GRAY, (pole.left_top_corner[0], pole.left_top_corner[1], pole.width, pole.height))
        pygame.draw.rect(WIN, SQUARE_BLUE, (main_cube.left_top_corner[0], main_cube.left_top_corner[1],
                                            main_cube.width, main_cube.height))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

    pygame.quit()


d0 = 1
V0 = 0
SPRING_COEF = 1
AIR_RESISTANCE_COEF = 0.1
TIMESTEP = round(1/60, 3)

simulation_time = int(input("Enter simulation time(in seconds): "))
timestep = float(input("Enter timestep(in seconds): "))

springed_cube = SpringedObject(d0, V0, SPRING_COEF, AIR_RESISTANCE_COEF)    # ___
springed_cube.mainloop(simulation_time, timestep)

titles = ["Distance", "velocity"]
table = list(zip(springed_cube.distance_list, springed_cube.velocity_list))
table.insert(0, titles)

# graphing
# graphical_simulation(0.02, springed_cube)  # ___
graph_motion(springed_cube, titles)
