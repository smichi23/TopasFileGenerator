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
from topas_file_generator.phase_space.generate_phsp_files import generate_multiple_phsp_files
from topas_file_generator.LDR_brachy.iodine125_oncoseed_6711 import iodine125_oncoseed_6711_multiseed
from topas_file_generator.general_parameters_commands.overall_control_parameters import overall_control_parameters
from topas_file_generator.general_parameters_commands.world import world
from topas_file_generator.general_parameters_commands.brachytherapy_physics import brachytherapy_physics_tle
from topas_file_generator.general_parameters_commands.graphics import graphics
from topas_file_generator.general_parameters_commands.save_topas_file import save_parameters_to_file
from topas_file_generator.general_parameters_commands.run_TOPAS import run_topas

"""
TOPAS file generator example: LDR multi-source configuration using phase space sources

This example shows how to generate multiple phase spaces, one for each source, and use them in a
multi-source configuration. Note that the particle transport inside the source is done in the
phase space simulations. Therefore, primary photons are emitted from the surface of the source,
which is a common practice in the brachytherapy field.

Users need to specify the following:
1. The TOPAS binary file path that is normally at <your_installation_directory>/topas/bin/topas.
2. The name of the file in which the TOPAS parameters will be saved.
3. The name of the output file that saves the dose scoring report.

Note that this script considers the I-125 OncoSeed 6711 model. 
The selectseed model is also available for phase space generation, users need to import the corresponding model:
from topas_file_generator.LDR_brachy.iodine125_selectseed import iodine125_selectseed_multiseed
source_model = 'selectseed'
"""

TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
PHASE_SPACE_DIRECTORY = '/Users/franciscoberumen/Documents/topas_workdir/templates/phsp'
TOPAS_PARAMETERS_FILENAME = '/Users/franciscoberumen/Documents/topas_workdir/templates/multi_seed_phsp_test.txt'

source_model = 'oncoseed'
number_of_seeds = 4
histories_per_phsp = 700
positions_in_cm_x = np.array([1, 2, -1, 0.5])
positions_in_cm_y = np.array([1, 0, 0, 0.5])
positions_in_cm_z = np.array([-1, -1, 1, 0.5])

generate_multiple_phsp_files(source_model=source_model,
                             topas_binary_path=TOPAS_BINARY_PATH,
                             directory_to_save_phsp=PHASE_SPACE_DIRECTORY,
                             number_of_phsp=number_of_seeds,
                             histories_per_phsp=histories_per_phsp)

overall_control_params = overall_control_parameters(pause_before_quit='"True"')
world_params = world()
physics_params = brachytherapy_physics_tle(cut_for_electron='1 cm')
source_params = iodine125_oncoseed_6711_multiseed(number_of_seeds=number_of_seeds,
                                                  positions_in_cm_x=positions_in_cm_x,
                                                  positions_in_cm_y=positions_in_cm_y,
                                                  positions_in_cm_z=positions_in_cm_z,
                                                  phsp=True,
                                                  phase_space_directory=PHASE_SPACE_DIRECTORY)
graphics_params = graphics(zoom=30, theta_angle='0 deg')
parameters_for_simulation = overall_control_params + world_params + physics_params + source_params + graphics_params

save_parameters_to_file(parameters_for_simulation, TOPAS_PARAMETERS_FILENAME)
run_topas(TOPAS_BINARY_PATH, TOPAS_PARAMETERS_FILENAME)
