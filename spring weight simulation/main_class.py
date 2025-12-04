import pprint


def handle_zeros(main_val: float, conditional_value: float, delta: float):
    if main_val == 0:
        if conditional_value >= 0:
            main_val = delta
        else:
            main_val = -delta

    return main_val


class SpringedObject:
    def __init__(self, starting_distance: float, starting_velocity: float, string_coefficient: float,
                 air_resistance_coefficient=0.0):

        self.VELOCITY_DELTA = 0.001

        self.distance = starting_distance
        self.velocity = handle_zeros(starting_velocity, starting_distance, -self.VELOCITY_DELTA)
        self.string_coefficient = string_coefficient
        self.air_resistance_coefficient = air_resistance_coefficient

        self.distance_list = []
        self.velocity_list = []
        self.graph_tangent = 0
        self.MAX_GRAPH_TANGENT = 10    # around tan(85)

    def get_acceleration(self):
        # u(-v) - kd --> -uv - kd
        return - self.air_resistance_coefficient * self.velocity - self.string_coefficient * self.distance

    def next_iter(self, time_step: float):
        """
        Calculates the next iteration of the simulation.

        :param time_step: duration between each iteration
        :return:
        """

        distance_delta = self.velocity * time_step
        self.distance += distance_delta

        self.velocity = handle_zeros(self.velocity, self.distance, -self.VELOCITY_DELTA)

        self.graph_tangent = self.get_acceleration() / self.velocity

        """
        when x -> d_max, v -> 0 and tan -> inf
        v and tan balance each other out 
        """

        self.velocity += self.graph_tangent * distance_delta

    # maybe wanna change parameters into timestap and simulation_time instead
    # TODO: make clean_list() for useful_functions
    def mainloop(self, simulation_time: int, time_step: float):
        """
        Completes the simulation full simulation and updates the distance_list and velocity_list

        :param simulation_time: duration of the simulation
        :param time_step: duration between each iteration
        :return:
        """
        # min_velocity = 0.001

        self.distance_list.append(self.distance)
        self.velocity_list.append(self.velocity)

        turns = int(simulation_time / time_step)
        pass

        for _ in range(turns):
            self.next_iter(time_step)

            self.distance_list.append(self.distance)
            self.velocity_list.append(self.velocity)


if __name__ == '__main__':
    d0 = 1
    V0 = 0
    SPRING_COEF = 1
    AIR_RESISTANCE_COEF = 0.1
    SIMULATION_TIME = 20
    TIMESTEP = 0.02

    springed_cube = SpringedObject(d0, V0, SPRING_COEF, AIR_RESISTANCE_COEF)
    springed_cube.mainloop(SIMULATION_TIME, TIMESTEP)

    titles = ["Distance", "velocity"]
    table = list(zip(springed_cube.distance_list, springed_cube.velocity_list))
    table.insert(0, titles)

    pprint.pp(table)
