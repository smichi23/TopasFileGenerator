from topas_file_generator.HDR_brachy.iridium192_TG186 import *
from topas_file_generator.HDR_brachy.iridium192_flexisource import *
from topas_file_generator.HDR_brachy.iridium192_microselectronv2 import *

from topas_file_generator.general_parameters_commands.world import *
from topas_file_generator.general_parameters_commands.brachytherapy_physics import *
from topas_file_generator.general_parameters_commands.graphics import *
from topas_file_generator.general_parameters_commands.save_topas_file import *
from topas_file_generator.general_parameters_commands.run_TOPAS import *


TOPAS_BINARY_PATH = '/home/fberumenm/topas/bin/topas' #'/Applications/topas/bin/topas'
FILENAME = '/home/fberumenm/test.txt' #'/Users/fberumen/Documents/topas_workdir/templates/test.txt'
WORLD = world()
PHYSICS = brachytherapy_physics_tle(cut_for_electron='10 cm')
SOURCE = iridium192_microselectronv2(number_of_histories='10', trans_y='1.0 mm')
GRAPHICS = graphics(phi_angle='0 deg')

parameters_to_visualize_the_source = WORLD + PHYSICS + SOURCE + GRAPHICS

save_topas_parameters_to_file(parameters_to_visualize_the_source, FILENAME)

run_topas(TOPAS_BINARY_PATH, FILENAME)

