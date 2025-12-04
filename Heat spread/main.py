import sys
import pygame
import base

sys.path.append(r"/home/meeee/Desktop/projects/Other")
from lattice3d import *
from base_classes import *


# ________Globals________
WIDTH, HEIGHT = 600, 600
FPS = 60
WIN = pygame.display.set_mode((WIDTH, HEIGHT))


SCALE_TO_DISPLAY = {
        "x": Map((-1, 1), (0, WIDTH)),
        "y": Map((-1, 1), (HEIGHT, 0))
    }
COLOURS = {
    "BACKGROUND_GRAY": (14, 14, 14),
    "LIGHTER_GRAY": (49, 49, 49),
    "SQUARE_BLUE": (41, 124, 190),
    "SYNTH_PURPLE": (193, 84, 193),
}
# _________________________


def update_temperature(_grid: base.Grid, k=0.02):
# k is per second
    _out = []
    peaks_raw_grid = base.reshape([_peak.peak[1] for _peak in _grid.peaks], _grid.order)

    # selects particular cell
    for current_row_ind in range(_grid.order):
        for current_column_ind in range(_grid.order):
            # for each cell,
            adjacent_vals = []
            unfiltered_adjacent_inds = [
                [current_row_ind, current_column_ind-1],
                [current_row_ind, current_column_ind+1],
                [current_row_ind-1, current_column_ind],
                [current_row_ind+1, current_column_ind]
            ]

            for _row_ind, _column_ind in unfiltered_adjacent_inds:
                if not (_row_ind < 0 or _row_ind >= _grid.order or _column_ind < 0 or _column_ind >= _grid.order):
                    adjacent_vals.append(peaks_raw_grid[_row_ind][_column_ind])

            temperature_delta = 0
            for aVal in adjacent_vals:
                # /FPS to take difference per frame
                temperature_delta += k * (aVal - peaks_raw_grid[current_row_ind][current_column_ind]) / FPS

            #current_cell.peak += temperature.delta
            _grid.peaks[(current_row_ind*_grid.order + current_column_ind)].peak[1] += temperature_delta


pygame.display.set_caption("floor test")

# defining lattice
line_grid_args = {
    "z_horizon": 5,
    "x_step": 0.25,
    "z_start": 1.50,
    "x_horizon": 2,
    "y_floor": -1.5
}
# peak gen
TILE_AMOUNT_SIDE = 4
# PEAK_Y_DELTA = 0.8

starting_temps = [
    [-1.5, -1.5, -1.5, -1.5],
    [-1.5, -1.3, -0.5, -1.5],
    [-1.4, -0.5, -0.2, -1.3],
    [-1.5, -1.5, -1.5, -1.5]
]

base_grid = base.Grid(**line_grid_args)
base_grid.fragment(TILE_AMOUNT_SIDE)
base_grid.ch_verticals(starting_temps)

render_dgrid(base_grid.line_grid, base_grid.peaks, WIN, COLOURS["SQUARE_BLUE"], SCALE_TO_DISPLAY)

run = True
clock = pygame.time.Clock()

while run:
    clock.tick(60)
    WIN.fill(COLOURS["BACKGROUND_GRAY"])

    update_temperature(base_grid, k=0.08)
    render_dgrid(base_grid.line_grid, base_grid.peaks, WIN, COLOURS["SQUARE_BLUE"], SCALE_TO_DISPLAY)

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()