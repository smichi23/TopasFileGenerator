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

from topas_file_generator.HDR_brachy.iridium192_microselectronv2 import iridium192_microselectronv2
from topas_file_generator.general_parameters_commands.world import world
from topas_file_generator.general_parameters_commands.brachytherapy_physics import brachytherapy_physics_tle
from topas_file_generator.general_parameters_commands.graphics import graphics
from topas_file_generator.general_parameters_commands.save_topas_file import save_parameters_to_file
from topas_file_generator.general_parameters_commands.run_TOPAS import run_topas

"""
TOPAS file generator example: visualization of an HDR source

This example presents the needed TOPAS parameters to visualize the Ir-192 microSelectron v2 source.
Users need to specify the following:
1. The TOPAS binary file path that is normally at <your_installation_directory>/topas/bin/topas.
2. The name of the file in which the TOPAS parameters will be saved.

Users can visualize the TG186 and the flexisource models as well; import the model and change the source accordingly:
from topas_file_generator.HDR_brachy.iridium192_TG186 import iridium192_TG186
from topas_file_generator.HDR_brachy.iridium192_flexisource import iridium192_flexisource
"""

TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
TOPAS_PARAMETERS_FILENAME = '/Users/franciscoberumen/Documents/topas_workdir/templates/test.txt'

world_params = world()
physics_params = brachytherapy_physics_tle(cut_for_electron='10 cm')
source_params = iridium192_microselectronv2(number_of_histories='10',
                                            trans_y='2.0 mm')
graphics_params = graphics(phi_angle='30 deg')
parameters_to_visualize_the_source = world_params + physics_params + source_params + graphics_params

save_parameters_to_file(parameters_to_visualize_the_source, TOPAS_PARAMETERS_FILENAME)
run_topas(TOPAS_BINARY_PATH, TOPAS_PARAMETERS_FILENAME)
