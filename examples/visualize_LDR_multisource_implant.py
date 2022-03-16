import numpy as np

from topas_file_generator.LDR_brachy.iodine125_select_seed import *
from topas_file_generator.LDR_brachy.cesium131_isoray_cs_1_rev2 import *

from topas_file_generator.general_parameters_commands.world import *
from topas_file_generator.general_parameters_commands.brachytherapy_physics import *
from topas_file_generator.general_parameters_commands.graphics import *
from topas_file_generator.general_parameters_commands.save_topas_file import *
from topas_file_generator.general_parameters_commands.run_TOPAS import *


TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
FILENAME = '/Users/fberumen/Documents/topas_workdir/templates/test.txt'
WORLD = world()
PHYSICS = brachytherapy_physics_tle(cut_for_electron='1 cm')

positions_in_cm_x = np.array([1, 2, -1, 0.5])
positions_in_cm_y = np.array([1, 0, 0, 0.5])
positions_in_cm_z = np.array([-1, -1, 1, 0.5])
SOURCE = cesium131_isoray_cs1_rev2_multiseed(number_of_seeds=4,
                                        positions_in_cm_x=positions_in_cm_x,
                                        positions_in_cm_y=positions_in_cm_y,
                                        positions_in_cm_z=positions_in_cm_z)#,phsp=False)
GRAPHICS = graphics(zoom=10)

parameters_to_visualize_the_source = WORLD + PHYSICS + SOURCE + GRAPHICS

save_topas_parameters_to_file(parameters_to_visualize_the_source, FILENAME)

run_topas(TOPAS_BINARY_PATH, FILENAME)

