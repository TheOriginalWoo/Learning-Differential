import numpy as np
import sys
import pygame
import math

sys.path.append(r"/home/meeee/Desktop/projects/useful_functions")

import tools


class Planet:
    def __init__(self, mass, d0: np.ndarray[float, float], v0: np.ndarray[float, float], size):
        v_damper = 0.005

        # temp solution
        self.size = size

        self.mass = mass
        self.position = d0
        self.velocity = v_damper * v0
        self.acc = np.array([0.0, 0.0])
        self.distance_from_origin = 1

    def calculate_acc(self, planet_list: list):
        # a = km/r^2 ; m = not self a.k.a other mass
        # TODO: make individual x, y directions
        # G = 6.67 * 10 ** (-11)
        k = 0.0005 * 20
        self.acc = np.array([0.0, 0.0])
        min_diff = 0.4
        x, y = 0, 1
        acc_direction = 1

        for other_planet in planet_list:
            if other_planet != self:
                angle = math.atan2(other_planet.position[y] - self.position[y],
                                   other_planet.position[x] - self.position[x])

                self.distance_from_origin = math.hypot(self.position[x], self.position[y])
                other_planet.distance_from_origin = math.hypot(other_planet.position[x], other_planet.position[y])

                d_diff = (other_planet.distance_from_origin - self.distance_from_origin)
                if abs(d_diff) < min_diff:
                    d_diff = min_diff

                total_acc = k * other_planet.mass / d_diff**2
                self.acc[x] += math.cos(angle) * total_acc
                self.acc[y] += math.sin(angle) * total_acc

    def update_position(self, timestep: float):
        self.velocity += self.acc * timestep
        self.position += self.velocity * timestep



# def translate_velocity(dimension: int, far_reach_time: int, rel_velocity: np.ndarray):
#     """
#     Translates velocity from relative units to units that match with the pygame window.
#     :return:
#     """
#     return rel_velocity * dimension / far_reach_time


if __name__ == "__main__":
    WIDTH = 600
    HEIGHT = 600
    DISTANCE_SCALE = 10
    _timestep = 0.02
    elapsed_time = 0.0
    window_scale = tools.Map((0.0, DISTANCE_SCALE), (0.0, WIDTH))

    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Spring Simulation")

    # relative
    planet1_d0 = DISTANCE_SCALE * np.array([0.5, 0.5])
    planet2_d0 = DISTANCE_SCALE * np.array([0.3, 0.3])
    planet3_d0 = DISTANCE_SCALE * np.array([0.7, 0.4])

    planet1_mass = 10
    planet2_mass = 2
    planet3_mass = 3

    planet1_v0 = np.array([0.0, 0.0])
    planet2_v0 = np.array([40, -40])   # prev: 60
    planet3_v0 = np.array([0.0, 80])

    planet1 = Planet(planet1_mass, planet1_d0, planet1_v0, 20)
    planet2 = Planet(planet2_mass, planet2_d0, planet2_v0, 4)
    planet3 = Planet(planet3_mass, planet3_d0, planet3_v0, 6)

    planets = [planet1, planet2] # , planet3

    run = True
    clock = pygame.time.Clock()

    while run:
        elapsed_time += _timestep
        WIN.fill((0, 0, 0))
        clock.tick(1 / _timestep)

        for planet in planets:
            planet_center = window_scale.covert(planet.position)
            pygame.draw.circle(WIN, "BLUE", planet_center, planet.size)

            planet.calculate_acc(planets)
            planet.update_position(_timestep)

        print(f"{round(elapsed_time, 5)}\t{planets[1].acc}\t{planets[0].position[1] - planets[1].position[1]}")

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

    pygame.quit()


