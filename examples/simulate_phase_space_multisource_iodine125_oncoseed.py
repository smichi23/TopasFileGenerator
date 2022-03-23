import numpy as np
from topas_file_generator.phase_space.generate_multiple_phsp_files_iodine125_oncoseed import *

TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
PHASE_SPACE_DIRECTORY  = '/Users/fberumen/Documents/topas_workdir/templates/phsp'
FILENAME = '/Users/fberumen/Documents/topas_workdir/templates/phsp_multisource_simulation.txt'

NUMBER_OF_SEEDS = 4
HISTORIES_PER_PHSP = 600
positions_in_cm_x = np.array([1, 2, -1, 0.5])
positions_in_cm_y = np.array([1, 0, 0, 0.5])
positions_in_cm_z = np.array([-1, -1, 1, 0.5])

generate_multiple_phsp_files_iodine125_oncoseed(topas_binary_path=TOPAS_BINARY_PATH,
                                                phase_space_directory=PHASE_SPACE_DIRECTORY,
                                                number_of_phsp=NUMBER_OF_SEEDS,
                                                histories_per_phsp=HISTORIES_PER_PHSP)

OVERALL_CONTROL = overall_control_parameters(pause_before_quit='"True"')
WORLD = world()
PHYSICS = brachytherapy_physics_tle(cut_for_electron='1 cm')
SOURCE = iodine125_oncoseed_6711_multiseed(number_of_seeds=NUMBER_OF_SEEDS,
                                           positions_in_cm_x=positions_in_cm_x,
                                           positions_in_cm_y=positions_in_cm_y,
                                           positions_in_cm_z=positions_in_cm_z,
                                           phsp=True,
                                           phase_space_directory=PHASE_SPACE_DIRECTORY)
GRAPHICS = graphics(enable='"True"', zoom=30, theta_angle='0 deg')

topas_params = OVERALL_CONTROL + WORLD + PHYSICS + SOURCE + GRAPHICS

save_topas_parameters_to_file(topas_params, FILENAME)

run_topas(TOPAS_BINARY_PATH, FILENAME)
