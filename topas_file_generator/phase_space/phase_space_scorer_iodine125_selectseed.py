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


def get_phase_space_paths(dir_name, phase_space_filename='phase_space_select_seed'):
    phase_space_cylinder = os.path.join(dir_name, phase_space_filename+'_cylinder_temp')
    phase_space_cap_left = os.path.join(dir_name, phase_space_filename+'_cap_left_temp')
    phase_space_cap_right = os.path.join(dir_name, phase_space_filename+'_cap_right_temp')
    return phase_space_cylinder,phase_space_cap_left,phase_space_cap_right


def phase_space_scorer_select_seed(dir_to_save_phsp):
    phsp_cylinder_path, phsp_cap_left, phsp_cap_right = get_phase_space_paths(dir_to_save_phsp)
    phase_space_cylinder = phase_space_scorer(component_name='PhaseSpaceAtCylinder',
                                              surface='"SelectSeedTitaniumTube0/OuterCurvedSurface"',
                                              output_filename='"'+phsp_cylinder_path+'"')

    phase_space_cap_left = phase_space_scorer(component_name='PhaseSpaceAtCapLeft',
                                              surface='"SelectSeedTitaniumCapL0/OuterCurvedSurface"',
                                              output_filename='"'+phsp_cap_left+'"')

    phase_space_cap_right = phase_space_scorer(component_name='PhaseSpaceAtCapRight',
                                               surface='"SelectSeedTitaniumCapR0/OuterCurvedSurface"',
                                               output_filename='"'+phsp_cap_right+'"')

    return phase_space_cylinder + phase_space_cap_left + phase_space_cap_right


# DIRECTORY_TO_SAVE_PHASE_SPACE = '/home/fberumenm/topas_workdir/templates'
# print(phase_space_scorer_select_seed(DIRECTORY_TO_SAVE_PHASE_SPACE))


