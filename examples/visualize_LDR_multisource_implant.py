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
from topas_file_generator.LDR_brachy.iodine125_selectseed import iodine125_selectseed_multiseed
from topas_file_generator.general_parameters_commands.overall_control_parameters import overall_control_parameters
from topas_file_generator.general_parameters_commands.world import world
from topas_file_generator.general_parameters_commands.brachytherapy_physics import brachytherapy_physics_tle
from topas_file_generator.general_parameters_commands.graphics import graphics
from topas_file_generator.general_parameters_commands.save_topas_file import save_parameters_to_file
from topas_file_generator.general_parameters_commands.run_TOPAS import run_topas

"""
TOPAS file generator example: visualization of an LDR multisource implant

This example presents the visualization of several I-125 SelectSeed sources.
Users need to specify the following:
1. The TOPAS binary file path that is normally at <your_installation_directory>/topas/bin/topas.
2. The name of the file in which the TOPAS parameters will be saved.

Users can visualize other LDR models as well (12 in total). Import the desired model and change the source accordingly:
from topas_file_generator.LDR_brachy.cesium131_isoray_cs_1_rev2 import cesium131_isoray_cs1_rev2_multiseed
from topas_file_generator.LDR_brachy.iodine125_bard_stm_1251 import iodine125_bard_stm_1251_multiseed
from topas_file_generator.LDR_brachy.iodine125_best_2301 import iodine125_best_2301_multiseed
from topas_file_generator.LDR_brachy.iodine125_iso_aid_iai_125a import iodine125_iso_aid_iai_125a_multiseed
from topas_file_generator.LDR_brachy.iodine125_oncoseed_6711 import iodine125_oncoseed_6711_multiseed
from topas_file_generator.LDR_brachy.iodine125_sl_125 import iodine125_sl_125_multiseed
from topas_file_generator.LDR_brachy.iodine125_theragenic_agx100 import iodine125_theragenic_agx100_multiseed
from topas_file_generator.LDR_brachy.palladium103_best_2335 import palladium103_best_2335_multiseed
from topas_file_generator.LDR_brachy.palladium103_ia_pd103a import palladium103_ia_pd103a_multiseed
from topas_file_generator.LDR_brachy.palladium103_theraseed200_heavy import palladium103_theraseed200_heavy_multiseed
from topas_file_generator.LDR_brachy.palladium103_theraseed200_light import palladium103_theraseed200_light_multiseed
"""

TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
TOPAS_PARAMETERS_FILENAME = '/Users/fberumen/Documents/topas_workdir/templates/test.txt'

number_of_seeds = 4
positions_in_cm_x = np.array([0, 3, 1, 1.5])
positions_in_cm_y = np.array([1, 0, 0, 0.5])
positions_in_cm_z = np.array([-1, -1, 1, 0.5])

overall_control_params = overall_control_parameters(pause_before_quit='"True"')
world_params = world()
physics_params = brachytherapy_physics_tle(cut_for_electron='1 cm')
source_params = iodine125_selectseed_multiseed(number_of_seeds=number_of_seeds,
                                               positions_in_cm_x=positions_in_cm_x,
                                               positions_in_cm_y=positions_in_cm_y,
                                               positions_in_cm_z=positions_in_cm_z)
graphics_params = graphics(enable='"True"', zoom='15', theta_angle='25 deg', axes_size='1 cm')
parameters_to_visualize_sources = overall_control_params + world_params + physics_params + source_params + graphics_params

save_parameters_to_file(parameters_to_visualize_sources, TOPAS_PARAMETERS_FILENAME)
run_topas(TOPAS_BINARY_PATH, TOPAS_PARAMETERS_FILENAME)
