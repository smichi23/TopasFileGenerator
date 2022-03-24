from topas_file_generator.HDR_brachy.iridium192_TG186 import *
from topas_file_generator.HDR_brachy.iridium192_flexisource import *
from topas_file_generator.HDR_brachy.iridium192_microselectronv2 import *

from topas_file_generator.general_parameters_commands.overall_control_parameters import *
from topas_file_generator.general_parameters_commands.world import *
from topas_file_generator.general_parameters_commands.brachytherapy_physics import *
from topas_file_generator.general_parameters_commands.graphics import *
from topas_file_generator.general_parameters_commands.save_topas_file import *
from topas_file_generator.general_parameters_commands.run_TOPAS import *


TOPAS_BINARY_PATH = '/home/fberumenm/topas/bin/topas' #'/Applications/topas/bin/topas'
FILENAME = '/home/fberumenm/test.txt' #'/Users/fberumen/Documents/topas_workdir/templates/test.txt'
visualization = '"True"'

number_of_dwells = 4
dwell_times = np.array([10, 30, 50, 100])
trans_x = np.array([1, 2, -1, 0.5])
trans_y = np.array([1, 0, 0, 0.5])
trans_z = np.array([10, 5, 0, -5])
rot_x = np.array([0, 15, 45, 60])
rot_y = np.array([0, 0, 0, 0])
rot_z = np.array([0, 0, 0, 0])
total_histories = 200

OVERALL_CONTROL = overall_control_parameters(pause_before_quit=visualization)

WORLD = world()

PHYSICS = brachytherapy_physics_tle(cut_for_electron='10 cm')

SOURCE = iridium192_flexisource_time_features(number_of_dwells=number_of_dwells,
                                              dwell_times=dwell_times,
                                              trans_in_mm_x=trans_x,
                                              trans_in_mm_y=trans_y,
                                              trans_in_mm_z=trans_z,
                                              rot_in_deg_x=rot_x,
                                              rot_in_deg_y=rot_y,
                                              rot_in_deg_z=rot_z,
                                              total_histories=total_histories)

GRAPHICS = graphics(enable=visualization, phi_angle='0 deg', zoom=30)

parameters_to_visualize_the_source = OVERALL_CONTROL + WORLD + PHYSICS + SOURCE + GRAPHICS

save_topas_parameters_to_file(parameters_to_visualize_the_source, FILENAME)

run_topas(TOPAS_BINARY_PATH, FILENAME)

