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


from topas_file_generator.HDR_brachy.iridium192_TG186 import iridium192_TG186
from topas_file_generator.scorers.fluence_scorer_TG43 import air_kerma_strength_fluence_scorer_and_geometry_TG43
from topas_file_generator.general_parameters_commands.overall_control_parameters import overall_control_parameters
from topas_file_generator.general_parameters_commands.world import world
from topas_file_generator.general_parameters_commands.brachytherapy_physics import brachytherapy_physics_tle
from topas_file_generator.general_parameters_commands.graphics import graphics
from topas_file_generator.general_parameters_commands.save_topas_file import save_parameters_to_file
from topas_file_generator.general_parameters_commands.run_TOPAS import run_topas

"""
TOPAS file generator example: fluence scoring for the air-kerma strength TG-43 calculation.

This example shows how to score the photon fluence following the TG-43 recommendations.
Users need to specify the following:
1. The TOPAS binary file path that is normally at <your_installation_directory>/topas/bin/topas.
2. The name of the file in which the TOPAS parameters will be saved.
3. The name of the output file that saves the dose scoring report.

The script constructs all the needed parameters for the simulation (*_params variables), save the file,
and run it after. Users can change the values of the TOPAS parameters as needed.
"""

TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
TOPAS_PARAMETERS_FILENAME = '/Users/franciscoberumen/Documents/topas_workdir/templates/test.txt'
OUTPUT_FILENAME = '"/Users/franciscoberumen/Documents/topas_workdir/templates/fluence"'

overall_control_params = overall_control_parameters(pause_before_quit='"True"')
world_params = world(hlx='105 cm',
                     hly='105 cm',
                     hlz='105 cm',
                     world_material='"Vacuum"')
physics_params = brachytherapy_physics_tle(cut_for_electron='10 cm')
source_params = iridium192_TG186(number_of_histories=10000)
scorer_params = air_kerma_strength_fluence_scorer_and_geometry_TG43(mode='HDR',
                                                                    isotope='iridium192',
                                                                    output_filename=OUTPUT_FILENAME)
graphics_params = graphics(enable='"False"')
parameters_for_simulation = overall_control_params + world_params + physics_params + source_params + scorer_params + graphics_params

save_parameters_to_file(parameters_for_simulation, TOPAS_PARAMETERS_FILENAME)
run_topas(TOPAS_BINARY_PATH, TOPAS_PARAMETERS_FILENAME)
