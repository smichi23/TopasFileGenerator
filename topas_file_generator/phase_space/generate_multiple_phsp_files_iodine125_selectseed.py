from topas_file_generator.phase_space.score_phase_space_iodine125_selectseed import *
import random
import os


def generate_multiple_phsp_files_iodine125_selectseed(topas_binary_path,
                                                      phase_space_directory,
                                                      number_of_phsp=2,
                                                      name_of_phase_space='phase_space_select_seed',
                                                      histories_per_phsp=100000):

    for i in range(number_of_phsp):
        name_of_phsp_per_index = name_of_phase_space + '_{index}'.format(index=str(i))
        topas_parameters_filename = os.path.join(phase_space_directory, name_of_phsp_per_index + '.txt')
        random_seed = random.randint(1, 1000000000)

        score_and_merge_phase_space_iodine125_select_seed(topas_binary_path=topas_binary_path,
                                                          topas_parameters_full_path=topas_parameters_filename,
                                                          directory_to_save_phsp=phase_space_directory,
                                                          name_of_merged_phsp=name_of_phsp_per_index,
                                                          histories_per_phsp=histories_per_phsp,
                                                          seed=random_seed)

    return


# TOPAS_BINARY_PATH = '/home/fberumenm/topas/bin/topas'
# PHASE_SPACE_DIRECTORY = '/home/fberumenm/topas_workdir/templates'
# NUMBER_OF_PHSP = 3
# HISTORIES_PER_PHSP = 100000
#
# generate_multiple_phsp_files_iodine125_selectseed(topas_binary_path=TOPAS_BINARY_PATH,
#                                                   phase_space_directory=PHASE_SPACE_DIRECTORY,
#                                                   number_of_phsp=NUMBER_OF_PHSP,
#                                                   histories_per_phsp=HISTORIES_PER_PHSP)


