# Copyright (C) 2023 Samuel Ouellet, Francisco Berumen and Luc Beaulieu

# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.

# You should have received a copy of the GNU Affero General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

import numpy as np
from topas_file_generator.HDR_brachy.iridium192_flexisource import iridium192_flexisource_time_features
from topas_file_generator.general_parameters_commands.overall_control_parameters import overall_control_parameters
from topas_file_generator.general_parameters_commands.world import world
from topas_file_generator.general_parameters_commands.brachytherapy_physics import brachytherapy_physics_tle
from topas_file_generator.general_parameters_commands.graphics import graphics
from topas_file_generator.general_parameters_commands.save_topas_file import save_parameters_to_file
from topas_file_generator.general_parameters_commands.run_TOPAS import run_topas

"""
TOPAS file generator example: HDR case using the Time Feature System of TOPAS

This example shows how to fully simulate and HDR case using the Time Feature System.
Given the dwell positions and rotation transformations, the script generates the
parameters to move and rotate the source. Given the dwell times, the number of histories
changes accordingly.

Users need to specify the following:
1. The TOPAS binary file path that is normally at <your_installation_directory>/topas/bin/topas.
2. The name of the file in which the TOPAS parameters will be saved.

Users can change the initial plan (dwells positions, times, etc) as desired. 
"""

TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
TOPAS_PARAMETERS_FILENAME = '/Users/franciscoberumen/Documents/topas_workdir/templates/test.txt'

number_of_dwells = 4
dwell_times = np.array([10, 30, 50, 100])
trans_x = np.array([1, 2, -1, 0.5])
trans_y = np.array([1, 0, 0, 0.5])
trans_z = np.array([10, 5, 0, -5])
rot_x = np.array([0, 15, 45, 60])
rot_y = np.array([0, 0, 0, 0])
rot_z = np.array([0, 0, 0, 0])
total_histories = 200

visualization = '"True"'
overall_control_params = overall_control_parameters(pause_before_quit=visualization)
world_params = world()
physics_params = brachytherapy_physics_tle(cut_for_electron='10 cm')
source_params = iridium192_flexisource_time_features(number_of_dwells=number_of_dwells,
                                                     dwell_times=dwell_times,
                                                     trans_in_mm_x=trans_x,
                                                     trans_in_mm_y=trans_y,
                                                     trans_in_mm_z=trans_z,
                                                     rot_in_deg_x=rot_x,
                                                     rot_in_deg_y=rot_y,
                                                     rot_in_deg_z=rot_z,
                                                     total_histories=total_histories)
graphics_params = graphics(enable=visualization, phi_angle='0 deg', zoom=30)
parameters_for_simulation = overall_control_params + world_params + physics_params + source_params + graphics_params

save_parameters_to_file(parameters_for_simulation, TOPAS_PARAMETERS_FILENAME)
run_topas(TOPAS_BINARY_PATH, TOPAS_PARAMETERS_FILENAME)
