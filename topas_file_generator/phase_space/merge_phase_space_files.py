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

import os
from topas_file_generator.phase_space.phase_space_header import *


def get_attributes_for_merged_header_a_cylinder_and_two_caps(directory_phsp_files):
    phsp_filename_cylinder = os.path.join(directory_phsp_files, 'phsp_cylinder_temp')
    phsp_filename_cap_left = os.path.join(directory_phsp_files, 'phsp_cap_left_temp')
    phsp_filename_cap_right = os.path.join(directory_phsp_files, 'phsp_cap_right_temp')

    histories_cyl, reached_cyl, scored_cyl, nb_gamma_cyl, min_ke_gamma_cyl, max_ke_gamma_cyl = get_attributes_from_header_file(phsp_filename_cylinder+'.header')
    histories_cap_l, reached_cap_l, scored_cap_l, nb_gamma_cap_l, min_ke_gamma_cap_l, max_ke_gamma_cap_l = get_attributes_from_header_file(phsp_filename_cap_left + '.header')
    histories_cap_r, reached_cap_r, scored_cap_r, nb_gamma_cap_r, min_ke_gamma_cap_r, max_ke_gamma_cap_r = get_attributes_from_header_file(phsp_filename_cap_right + '.header')

    histories_merged = histories_cyl
    reached_merged = reached_cyl + reached_cap_l + reached_cap_r
    scored_merged = scored_cyl + scored_cap_l + scored_cap_r
    nb_gamma_merged = nb_gamma_cyl + nb_gamma_cap_l + nb_gamma_cap_r
    min_ke_gamma_merged = min(min_ke_gamma_cyl, min_ke_gamma_cap_l, min_ke_gamma_cap_r)
    max_ke_gamma_merged = max(max_ke_gamma_cyl, max_ke_gamma_cap_l, max_ke_gamma_cap_r)

    return histories_merged, reached_merged, scored_merged, nb_gamma_merged, min_ke_gamma_merged, max_ke_gamma_merged


def merged_phsp_files_of_a_cylinder_and_two_caps(directory_phsp_files, filename_merged_phsp, clean_temporal_phsp_files=False):
    histories, reached, scored, nb_gamma, min_ke_gamma, max_ke_gamma = get_attributes_for_merged_header_a_cylinder_and_two_caps(directory_phsp_files)

    create_header_from_template(directory_phsp_files,
                                filename_merged_phsp+'.header',
                                histories,
                                reached,
                                scored,
                                nb_gamma,
                                min_ke_gamma,
                                max_ke_gamma)

    phsp_cylinder_filename = os.path.join(directory_phsp_files, 'phsp_cylinder_temp')
    phsp_cap_left_filename = os.path.join(directory_phsp_files, 'phsp_cap_left_temp')
    phsp_cap_right_filename = os.path.join(directory_phsp_files, 'phsp_cap_right_temp')

    os.system('cat {phsp_cap_l} {phsp_cap_r} >> {phsp_cyl}'.format(phsp_cap_l=phsp_cap_left_filename+'.phsp',
                                                                   phsp_cap_r=phsp_cap_right_filename+'.phsp',
                                                                   phsp_cyl=phsp_cylinder_filename+'.phsp'))

    os.rename(phsp_cylinder_filename+'.phsp', os.path.join(directory_phsp_files, filename_merged_phsp+'.phsp'))

    if clean_temporal_phsp_files:
        os.remove(phsp_cap_left_filename+'.phsp')
        os.remove(phsp_cap_left_filename+'.header')

        os.remove(phsp_cap_right_filename+'.phsp')
        os.remove(phsp_cap_right_filename+'.header')

        os.remove(phsp_cylinder_filename+'.header')

    return


