import sys
# import pygame
# import random
# import pprint

sys.path.append(r"/home/meeee/Desktop/projects/Other")
# from lattice3d, base_classes import *
from lattice3d import *
from base_classes import *


def unravel_peaks(_peaks, order):
    i = 0
    for _peak in _peaks:
        print(_peak.peak, end="\t")
        i += 1
        if i == order:
            print("")
            i = 0


def reshape(_list: list, order:int):
    """
    turns a list into a nxn array where n = order.

    :param _list:
    :param order:
    :return:
    """

    _out = []
    i = 0
    for _ in range(order):
        row = []
        for _ in range(order):
            row.append(_list[i])
            i += 1
        _out.append(row)
    return _out


def console_out_2d_list(list_2d: list[list[float]]):
    rows = len(list_2d)
    columns = len(list_2d[0])
    for i in range(rows):
        for j in range(columns):
            print(list_2d[i][j], end="\t")
        print("")


def _get_side_vertexes(start, end, delta):
    """
    Get corners of tiles

    :param start:
    :param end:
    :param delta:
    :return:
    """
    i = 0
    vertex_list = []
    while start + i*delta <= end:
        vertex_list.append(start + i*delta)
        i += 1
    return vertex_list


class Grid:
    def __init__(self, z_horizon: float, z_start: float, x_horizon: float, x_step: float, y_floor: float):
        self.z_horizon = z_horizon
        # self.x_step = x_step
        self.z_start = z_start
        self.x_horizon = x_horizon
        self.y_floor = y_floor
        self.line_grid = create_3d_dlines(z_horizon, x_step, z_start, x_horizon, y_floor)
        self.peaks = []
        self.order = 0

    def fragment(self, order):
        self.order = order
        self.is_fragmented = True
        x_delta = 2*self.x_horizon / order
        z_delta = (self.z_horizon - self.z_start) / order
        x_vertexes = _get_side_vertexes(-self.x_horizon, self.x_horizon, x_delta)
        z_vertexes = _get_side_vertexes(self.z_start, self.z_horizon, z_delta)

        for i in range(order):
            for j in range(order):
                peak_coord = [(x_vertexes[j+1] + x_vertexes[j]) / 2,
                              self.y_floor,
                              (z_vertexes[i+1] + z_vertexes[i]) / 2]
                # TODO: maybe make steepness changeable
                self.peaks.append(Peak(peak_coord, steepness=0.5, y_floor=self.y_floor))

    def ch_verticals(self, heights: list[list[float]]):
        if self.order == 0:
            raise Exception("grid is not fragmented. please run 'Grid.fragment' before this command")
        if len(heights) != self.order or len(heights[0]) != self.order:
            raise Exception("invalid shape for heights. heights must nxn where n='order'.")

        peaks_ind = 0
        for i in range(self.order):
            for j in range(self.order):
                self.peaks[peaks_ind].peak[1] = heights[i][j]
                peaks_ind += 1
