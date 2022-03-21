import numpy as np

from topas_file_generator.LDR_brachy.iodine125_select_seed import *
from topas_file_generator.general_parameters_commands.world import *
from topas_file_generator.general_parameters_commands.brachytherapy_physics import *
from topas_file_generator.general_parameters_commands.graphics import *
from topas_file_generator.general_parameters_commands.run_TOPAS import *
from topas_file_generator.general_parameters_commands.overall_control_parameters import *
from topas_file_generator.phase_space.merge_phase_space_files_iodine125_selectseed import *


def score_and_merge_phase_space_iodine125_select_seed(topas_binary_path:str,
                                                      topas_parameters_full_path:str,
                                                      directory_to_save_phsp:str,
                                                      name_of_merged_phsp:str,
                                                      histories_per_phsp=1000000,
                                                      clean_temp_phsp_files=True,
                                                      seed=1):
    overall_control_params = overall_control_parameters(pause_before_quit='"False"',
                                                        seed=seed)
    world_params = world(hlx='0.045 cm',
                         hly='0.045 cm',
                         hlz='0.230 cm',
                         world_material='"Vacuum"')
    physics_params = brachytherapy_physics_tle(cut_for_electron='1 cm')

    positions_in_cm_x = np.array([0])
    positions_in_cm_y = np.array([0])
    positions_in_cm_z = np.array([0])
    source_params = iodine125_selectseed_multiseed(number_of_seeds=1,
                                                   positions_in_cm_x=positions_in_cm_x,
                                                   positions_in_cm_y=positions_in_cm_y,
                                                   positions_in_cm_z=positions_in_cm_z,
                                                   histories_per_seed=histories_per_phsp)
    scorer_params = phase_space_scorer_select_seed(directory_to_save_phsp)
    graphics_params = graphics(enable='"False"')

    parameters_for_simulation = overall_control_params + world_params + physics_params + source_params + scorer_params + graphics_params

    save_topas_parameters_to_file(parameters_for_simulation, topas_parameters_full_path)

    run_topas(topas_binary_path, topas_parameters_full_path)

    merged_phsp_iodine125_select_seed(directory_to_save_phsp, name_of_merged_phsp, clean_temporal_phsp_files=clean_temp_phsp_files)

    return


# TOPAS_BINARY_PATH = '/home/fberumenm/topas/bin/topas'
# FILENAME = '/home/fberumenm/topas_workdir/templates/score_phsp.txt'
# DIRECTORY_TO_SAVE_PHASE_SPACE = '/home/fberumenm/topas_workdir/templates'
# NAME_OF_PHASE_SPACE = 'phase_space_test'
#
# score_and_merge_phase_space_iodine125_select_seed(topas_binary_path=TOPAS_BINARY_PATH,
#                                                   topas_parameters_full_path=FILENAME,
#                                                   directory_to_save_phsp=DIRECTORY_TO_SAVE_PHASE_SPACE,
#                                                   name_of_merged_phsp=NAME_OF_PHASE_SPACE,
#                                                   histories_per_phsp=10000000)