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
from string import Template

PHASE_SPACE_SCORER = Template("""
##### PHASE SPACE SCORER #####
s:Sc/${component_name}/Quantity                   = "PhaseSpace"
b:Sc/${component_name}/OutputToConsole            = "F"
s:Sc/${component_name}/Surface                    = ${surface}
s:Sc/${component_name}/OutputType                 = ${output_type}
s:Sc/${component_name}/OutputFile                 = ${output_filename}
i:Sc/${component_name}/OutputBufferSize           = ${output_buffer_size}
s:Sc/${component_name}/OnlyIncludeParticlesGoing  = "Out"
b:Sc/${component_name}/IncludeTOPASTime           = ${include_topas_time}
b:Sc/${component_name}/IncludeTimeOfFlight        = ${include_time_of_flight}
b:Sc/${component_name}/IncludeRunID               = ${include_run_id}
b:Sc/${component_name}/IncludeEventID             = ${include_event_id}
b:Sc/${component_name}/IncludeTrackID             = ${include_track_id}
b:Sc/${component_name}/IncludeParentID            = ${include_parent_id}
b:Sc/${component_name}/IncludeCreatorProcess      = ${include_creator_process}
b:Sc/${component_name}/IncludeVertexInfo          = ${include_vertex_info}
b:Sc/${component_name}/IncludeSeed                = ${include_seed}
sv:Sc/${component_name}/OnlyIncludeParticlesNamed = 1 "gamma"
s:Sc/${component_name}/IfOutputFileAlreadyExists  = "Overwrite"
""")


def phase_space_scorer(component_name,
                       surface,
                       output_filename,
                       output_type='"Binary"',
                       output_buffer_size='1000',
                       include_topas_time='"False"',
                       include_time_of_flight='"False"',
                       include_run_id='"False"',
                       include_event_id='"False"',
                       include_track_id='"False"',
                       include_parent_id='"False"',
                       include_creator_process='"False"',
                       include_vertex_info='"False"',
                       include_seed='"False"'):
    return PHASE_SPACE_SCORER.substitute(component_name=component_name,
                                         surface=surface,
                                         output_type=output_type,
                                         output_filename=output_filename,
                                         output_buffer_size=output_buffer_size,
                                         include_topas_time=include_topas_time,
                                         include_time_of_flight=include_time_of_flight,
                                         include_run_id=include_run_id,
                                         include_event_id=include_event_id,
                                         include_track_id=include_track_id,
                                         include_parent_id=include_parent_id,
                                         include_creator_process=include_creator_process,
                                         include_vertex_info=include_vertex_info,
                                         include_seed=include_seed)


def phase_space_scorer_topas_parameters(source_model:str, directory_phsp_files:str):
    output_filename_cylinder = '"' + os.path.join(directory_phsp_files, 'phsp_cylinder_temp') + '"'
    output_filename_cap_left = '"' + os.path.join(directory_phsp_files, 'phsp_cap_left_temp') + '"'
    output_filename_cap_right = '"' + os.path.join(directory_phsp_files, 'phsp_cap_right_temp') + '"'

    if source_model == 'selectseed':
        phsp_cylinder_params = phase_space_scorer(component_name='PhaseSpaceAtCylinder',
                                                  surface='"SelectSeedTitaniumTube0/OuterCurvedSurface"',
                                                  output_filename=output_filename_cylinder)

        phsp_cap_left_params = phase_space_scorer(component_name='PhaseSpaceAtCapLeft',
                                                  surface='"SelectSeedTitaniumCapL0/OuterCurvedSurface"',
                                                  output_filename=output_filename_cap_left)

        phsp_cap_right_params = phase_space_scorer(component_name='PhaseSpaceAtCapRight',
                                                   surface='"SelectSeedTitaniumCapR0/OuterCurvedSurface"',
                                                   output_filename=output_filename_cap_right)

        return phsp_cylinder_params + phsp_cap_left_params + phsp_cap_right_params

    if source_model == 'oncoseed':
        phsp_cylinder_params = phase_space_scorer(component_name='PhaseSpaceAtCylinder',
                                                  surface='"TitaniumCylinder0/OuterCurvedSurface"',
                                                  output_filename=output_filename_cylinder)

        phsp_cap_left_params = phase_space_scorer(component_name='PhaseSpaceAtCapLeft',
                                                  surface='"TitaniumLeftCap0/OuterCurvedSurface"',
                                                  output_filename=output_filename_cap_left)

        phsp_cap_right_params = phase_space_scorer(component_name='PhaseSpaceAtCapRight',
                                                   surface='"TitaniumRightCap0/OuterCurvedSurface"',
                                                   output_filename=output_filename_cap_right)

        return phsp_cylinder_params + phsp_cap_left_params + phsp_cap_right_params


# source_model = 'selectseed'
# DIRECTORY_TO_SAVE_PHASE_SPACE = '/home/fberumenm/topas_workdir/templates'
# print(phase_space_scorer_topas_parameters(source_model,DIRECTORY_TO_SAVE_PHASE_SPACE))







#
#
# def get_phase_space_paths(dir_name, phase_space_filename='phase_space'):
#     phase_space_cylinder = os.path.join(dir_name, phase_space_filename+'_cylinder_temp')
#     phase_space_cap_left = os.path.join(dir_name, phase_space_filename+'_cap_left_temp')
#     phase_space_cap_right = os.path.join(dir_name, phase_space_filename+'_cap_right_temp')
#     return phase_space_cylinder,phase_space_cap_left,phase_space_cap_right
#
#
# def phase_space_scorer_select_seed(dir_to_save_phsp):
#     phsp_cylinder_path, phsp_cap_left, phsp_cap_right = get_phase_space_paths(dir_to_save_phsp)
#     phase_space_cylinder = phase_space_scorer(component_name='PhaseSpaceAtCylinder',
#                                               surface='"SelectSeedTitaniumTube0/OuterCurvedSurface"',
#                                               output_filename='"'+phsp_cylinder_path+'"')
#
    # phase_space_cap_left = phase_space_scorer(component_name='PhaseSpaceAtCapLeft',
    #                                           surface='"SelectSeedTitaniumCapL0/OuterCurvedSurface"',
    #                                           output_filename='"'+phsp_cap_left+'"')
    #
    # phase_space_cap_right = phase_space_scorer(component_name='PhaseSpaceAtCapRight',
    #                                            surface='"SelectSeedTitaniumCapR0/OuterCurvedSurface"',
    #                                            output_filename='"'+phsp_cap_right+'"')
#
#     return phase_space_cylinder + phase_space_cap_left + phase_space_cap_right
#
#
# # DIRECTORY_TO_SAVE_PHASE_SPACE = '/home/fberumenm/topas_workdir/templates'
# # print(phase_space_scorer_select_seed(DIRECTORY_TO_SAVE_PHASE_SPACE))