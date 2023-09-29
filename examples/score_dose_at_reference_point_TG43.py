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
from topas_file_generator.general_parameters_commands.overall_control_parameters import overall_control_parameters
from topas_file_generator.general_parameters_commands.world import world
from topas_file_generator.general_parameters_commands.brachytherapy_physics import brachytherapy_physics_tle
from topas_file_generator.general_parameters_commands.graphics import graphics
from topas_file_generator.general_parameters_commands.save_topas_file import save_parameters_to_file
from topas_file_generator.general_parameters_commands.run_TOPAS import run_topas
from topas_file_generator.scorers.dose_at_reference_point_TG43 import dose_at_reference_point_scorer_and_geometry_TG43

"""
TOPAS file generator example: dose calculation at the TG-43 reference point.

This example shows how to score the dose at the TG-43 reference point needed for the dose-rate constant calculation.
Users need to specify the following:
1. The TOPAS binary file path that is normally at <your_installation_directory>/topas/bin/topas.
2. The name of the file in which the TOPAS parameters will be saved.
3. The name of the output file that saves the dose scoring report. 
4. Since the track-length estimator (TLE) is used for dose scoring, TOPAS needs the mu_en file.

The script constructs all the needed parameters for the simulation (*_params variables), save the file,
and run it after. Users can change the values of the TOPAS parameters as the method is called.
"""

TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
TOPAS_PARAMETERS_FILENAME = '/Users/franciscoberumen/Documents/topas_workdir/templates/test.txt'
OUTPUT_FILENAME = '"/Users/franciscoberumen/Documents/topas_workdir/templates/dose_at_ref_point_tle"'
MUEN_FILENAME = '"/Users/franciscoberumen/Documents/topas_workdir/templates/Muen.dat"'

overall_control_params = overall_control_parameters(pause_before_quit='"True"')
world_params = world(hlx='40 cm',
                     hly='40 cm',
                     hlz='40 cm')
physics_params = brachytherapy_physics_tle(cut_for_electron='10 cm')
source_params = iridium192_TG186(number_of_histories=10000)
scorer_params = dose_at_reference_point_scorer_and_geometry_TG43(low_energy_cutoff='10 keV',
                                                                 mu_en_filename=MUEN_FILENAME,
                                                                 output_filename=OUTPUT_FILENAME,
                                                                 scorer='TLE',
                                                                 scorer_geometry='ring')
graphics_params = graphics(enable='"False"')
parameters_for_simulation = overall_control_params + world_params + physics_params + source_params + scorer_params + graphics_params

save_parameters_to_file(parameters_for_simulation, TOPAS_PARAMETERS_FILENAME)
run_topas(TOPAS_BINARY_PATH, TOPAS_PARAMETERS_FILENAME)
