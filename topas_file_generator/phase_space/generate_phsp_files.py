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
import random

from topas_file_generator.LDR_brachy.iodine125_selectseed import *
from topas_file_generator.LDR_brachy.iodine125_oncoseed_6711 import *

from topas_file_generator.general_parameters_commands.overall_control_parameters import *
from topas_file_generator.general_parameters_commands.world import *
from topas_file_generator.general_parameters_commands.brachytherapy_physics import *
from topas_file_generator.general_parameters_commands.graphics import *
from topas_file_generator.general_parameters_commands.save_topas_file import *
from topas_file_generator.general_parameters_commands.run_TOPAS import *

from topas_file_generator.phase_space.phase_space_scorer_topas_parameters import *
from topas_file_generator.phase_space.merge_phase_space_files import *


def score_and_merge_phase_space(source_model,
                                topas_binary_path:str,
                                topas_parameters_filename:str,
                                directory_to_save_phsp:str,
                                histories=1000000,
                                seed=1,
                                merge_phsp_files=False,
                                filename_merged_phsp='merged_phsp',
                                visualization='"False"'):
    positions_in_cm_x = np.array([0])
    positions_in_cm_y = np.array([0])
    positions_in_cm_z = np.array([0])

    if source_model == 'selectseed':
        world_params = world(hlx='0.045 cm',
                             hly='0.045 cm',
                             hlz='0.230 cm',
                             world_material='"Vacuum"')

        source_params = iodine125_selectseed_multiseed(number_of_seeds=1,
                                                       positions_in_cm_x=positions_in_cm_x,
                                                       positions_in_cm_y=positions_in_cm_y,
                                                       positions_in_cm_z=positions_in_cm_z,
                                                       histories_per_seed=histories)
    elif source_model == 'oncoseed':
        world_params = world(hlx='0.045 cm',
                             hly='0.045 cm',
                             hlz='0.2325 cm',
                             world_material='"Vacuum"')

        source_params = iodine125_oncoseed_6711_multiseed(number_of_seeds=1,
                                                          positions_in_cm_x=positions_in_cm_x,
                                                          positions_in_cm_y=positions_in_cm_y,
                                                          positions_in_cm_z=positions_in_cm_z,
                                                          histories_per_seed=histories)
    else:
        return 'Only the selectseed and oncoseed models are valid'

    overall_control_params = overall_control_parameters(pause_before_quit=visualization, seed=seed)

    physics_params = brachytherapy_physics_tle(cut_for_electron='1 cm')

    scorer_params = phase_space_scorer_topas_parameters(source_model, directory_to_save_phsp)

    graphics_params = graphics(zoom='1', enable=visualization)

    parameters_for_simulation = overall_control_params + world_params + physics_params + source_params + scorer_params + graphics_params

    save_parameters_to_file(parameters_for_simulation, topas_parameters_filename)

    run_topas(topas_binary_path, topas_parameters_filename)

    if merge_phsp_files:

        merged_phsp_files_of_a_cylinder_and_two_caps(directory_phsp_files=directory_to_save_phsp,
                                                     filename_merged_phsp=filename_merged_phsp,
                                                     clean_temporal_phsp_files=True)

    return


def generate_multiple_phsp_files(source_model,
                                 topas_binary_path,
                                 directory_to_save_phsp,
                                 number_of_phsp=2,
                                 name_of_phase_space='phase_space',
                                 histories_per_phsp=100000):
    for i in range(number_of_phsp):
        name_of_phsp_per_index = name_of_phase_space + '_{model}_{index}'.format(model=source_model, index=str(i))
        topas_parameters_filename = os.path.join(directory_to_save_phsp, name_of_phsp_per_index + '.txt')
        random_seed = random.randint(1, 1000000000)

        score_and_merge_phase_space(source_model=source_model,
                                    topas_binary_path=topas_binary_path,
                                    topas_parameters_filename=topas_parameters_filename,
                                    directory_to_save_phsp=directory_to_save_phsp,
                                    histories=histories_per_phsp,
                                    seed=random_seed,
                                    merge_phsp_files=True,
                                    filename_merged_phsp=name_of_phsp_per_index)
    return


# SOURCE_MODEL = 'oncoseed'
# TOPAS_BINARY_PATH = '/Applications/topas/bin/topas'
# PHASE_SPACE_DIRECTORY = '/Users/fberumen/Documents/topas_workdir/templates/phsp'
# TOPAS_FILENAME = '/Users/fberumen/Documents/topas_workdir/templates/test.txt'
#
# NB_OF_PHSP = 4
# HISTORIES = 100000
#
# score_and_merge_phase_space(source_model=SOURCE_MODEL,
#                             topas_binary_path=TOPAS_BINARY_PATH,
#                             topas_parameters_filename=TOPAS_FILENAME,
#                             directory_to_save_phsp=PHASE_SPACE_DIRECTORY,
#                             histories=HISTORIES,
#                             visualization='"True"')
#
#
# generate_multiple_phsp_files(source_model=SOURCE_MODEL,
#                              topas_binary_path=TOPAS_BINARY_PATH,
#                              directory_to_save_phsp=PHASE_SPACE_DIRECTORY,
#                              number_of_phsp=NB_OF_PHSP,
#                              histories_per_phsp=HISTORIES)
