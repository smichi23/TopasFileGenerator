import numpy as np

from topas_file_generator.LDR_brachy.cesium131_isoray_cs_1_rev2 import *
from topas_file_generator.LDR_brachy.iodine125_selectseed import *
from topas_file_generator.LDR_brachy.iodine125_bard_stm_1251 import *
from topas_file_generator.LDR_brachy.iodine125_best_2301 import *
from topas_file_generator.LDR_brachy.iodine125_iso_aid_iai_125a import *
from topas_file_generator.LDR_brachy.iodine125_oncoseed_6711 import *
from topas_file_generator.LDR_brachy.iodine125_sl_125 import *
from topas_file_generator.LDR_brachy.iodine125_theragenic_agx100 import *
from topas_file_generator.LDR_brachy.palladium103_best_2335 import *
from topas_file_generator.LDR_brachy.palladium103_ia_pd103a import *
from topas_file_generator.LDR_brachy.palladium103_theraseed200_heavy import *
from topas_file_generator.LDR_brachy.palladium103_theraseed200_light import *

from topas_file_generator.general_parameters_commands.overall_control_parameters import *
from topas_file_generator.general_parameters_commands.world import *
from topas_file_generator.general_parameters_commands.brachytherapy_physics import *
from topas_file_generator.general_parameters_commands.graphics import *
from topas_file_generator.general_parameters_commands.save_topas_file import *
from topas_file_generator.general_parameters_commands.run_TOPAS import *


TOPAS_BINARY_PATH = '/home/fberumenm/topas/bin/topas'
FILENAME = '/home/fberumenm/topas_workdir/templates/test.txt'

OVERALL_CONTROL = overall_control_parameters(pause_before_quit='"True"')
WORLD = world()
PHYSICS = brachytherapy_physics_tle(cut_for_electron='1 cm')

positions_in_cm_x = np.array([1, 2, -1, 0.5])
positions_in_cm_y = np.array([1, 0, 0, 0.5])
positions_in_cm_z = np.array([-1, -1, 1, 0.5])
SOURCE = palladium103_theraseed200_light_multiseed(number_of_seeds=4,
                                        positions_in_cm_x=positions_in_cm_x,
                                        positions_in_cm_y=positions_in_cm_y,
                                        positions_in_cm_z=positions_in_cm_z)
GRAPHICS = graphics(zoom=15, theta_angle='25 deg')

parameters_to_visualize_the_source = OVERALL_CONTROL + WORLD + PHYSICS + SOURCE + GRAPHICS

save_topas_parameters_to_file(parameters_to_visualize_the_source, FILENAME)

run_topas(TOPAS_BINARY_PATH, FILENAME)

