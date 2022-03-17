import numpy as np

from topas_file_generator.LDR_brachy.iodine125_select_seed import *
from topas_file_generator.general_parameters_commands.world import *
from topas_file_generator.general_parameters_commands.brachytherapy_physics import *
from topas_file_generator.scorers.phase_space_scorer_iodine125_selectseed import *
from topas_file_generator.general_parameters_commands.graphics import *
from topas_file_generator.general_parameters_commands.save_topas_file import *
from topas_file_generator.general_parameters_commands.run_TOPAS import *


TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
FILENAME = '/Users/franciscoberumen/Documents/topas_workdir/templates/test.txt'
WORLD = world(hlx='0.045 cm',
              hly='0.045 cm',
              hlz='0.230 cm',
              world_material='"Vacuum"')
PHYSICS = brachytherapy_physics_tle(cut_for_electron='1 cm')

positions_in_cm_x = np.array([0])
positions_in_cm_y = np.array([0])
positions_in_cm_z = np.array([0])
SOURCE = iodine125_selectseed_multiseed(number_of_seeds=1,
                                        positions_in_cm_x=positions_in_cm_x,
                                        positions_in_cm_y=positions_in_cm_y,
                                        positions_in_cm_z=positions_in_cm_z,
                                        histories_per_seed=1000)
SCORER = phase_space_scorer_select_seed()
GRAPHICS = graphics(enable='"True"')

parameters_to_visualize_the_source = WORLD + PHYSICS + SOURCE + SCORER + GRAPHICS

save_topas_parameters_to_file(parameters_to_visualize_the_source, FILENAME)

run_topas(TOPAS_BINARY_PATH, FILENAME)

