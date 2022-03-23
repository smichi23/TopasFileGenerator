from topas_file_generator.phase_space.phase_space_scorer_iodine125_oncoseed6711 import *
from topas_file_generator.general_parameters_commands.save_topas_file import *

PHASE_SPACE_HEADER_TEMPLATE = Template("""TOPAS Binary Phase Space

Number of Original Histories: ${histories}
Number of Original Histories that Reached Phase Space: ${reached}
Number of Scored Particles: ${scored}
Number of Bytes per Particle: 34

Byte order of each record is as follows:
f4: Position X [cm]
f4: Position Y [cm]
f4: Position Z [cm]
f4: Direction Cosine X
f4: Direction Cosine Y
f4: Energy [MeV]
f4: Weight
i4: Particle Type (in PDG Format)
b1: Flag to tell if Third Direction Cosine is Negative (1 means true)
b1: Flag to tell if this is the First Scored Particle from this History (1 means true)

Number of gamma: ${nb_gamma}

Minimum Kinetic Energy of gamma: ${min_ke_gamma} MeV

Maximum Kinetic Energy of gamma: ${max_ke_gamma} MeV""")


def create_phsp_from_header_template(histories, reached, scored, nb_gamma, min_ke_gamma, max_ke_gamma):
    return PHASE_SPACE_HEADER_TEMPLATE.substitute(histories=histories,
                                                  reached=reached,
                                                  scored=scored,
                                                  nb_gamma=nb_gamma,
                                                  min_ke_gamma=min_ke_gamma,
                                                  max_ke_gamma=max_ke_gamma)


def decompose_file_in_lines(filename):
    file_in_lines = []
    with open(filename, 'rt') as file:
        for line in file:
            file_in_lines.append(line)
    return file_in_lines


def get_atributes_from_header_file(filename):
    file_in_lines = decompose_file_in_lines(filename)
    original_histories = int(file_in_lines[2].split(" ")[4])
    original_histories_that_reached_phase_space = int(file_in_lines[3].split(" ")[8])
    scored_particles = int(file_in_lines[4].split(" ")[4])
    nb_of_gamma = int(file_in_lines[19].split(" ")[3])
    min_kinetic_energy_of_gamma = float(file_in_lines[21].split(" ")[5])
    max_kinetic_energy_of_gamma = float(file_in_lines[23].split(" ")[5])
    return original_histories, original_histories_that_reached_phase_space, scored_particles, nb_of_gamma, min_kinetic_energy_of_gamma, max_kinetic_energy_of_gamma


def get_attributes_for_merged_header(directory_phsp):
    phase_space_cylinder, phase_space_cap_left, phase_space_cap_right = get_phase_space_paths(directory_phsp)
    histories_cyl, reached_cyl, scored_cyl, nb_gamma_cyl, min_ke_gamma_cyl, max_ke_gamma_cyl = get_atributes_from_header_file(phase_space_cylinder+'.header')
    histories_cap_l, reached_cap_l, scored_cap_l, nb_gamma_cap_l, min_ke_gamma_cap_l, max_ke_gamma_cap_l = get_atributes_from_header_file(phase_space_cap_left + '.header')
    histories_cap_r, reached_cap_r, scored_cap_r, nb_gamma_cap_r, min_ke_gamma_cap_r, max_ke_gamma_cap_r = get_atributes_from_header_file(phase_space_cap_right + '.header')

    histories_merged = histories_cyl
    reached_merged = reached_cyl + reached_cap_l + reached_cap_r
    scored_merged = scored_cyl + scored_cap_l + scored_cap_r
    nb_gamma_merged = nb_gamma_cyl + nb_gamma_cap_l + nb_gamma_cap_r
    min_ke_gamma_merged = min(min_ke_gamma_cyl, min_ke_gamma_cap_l, min_ke_gamma_cap_r)
    max_ke_gamma_merged = max(max_ke_gamma_cyl, max_ke_gamma_cap_l, max_ke_gamma_cap_r)

    return histories_merged, reached_merged, scored_merged, nb_gamma_merged, min_ke_gamma_merged, max_ke_gamma_merged


def create_header_for_merged_phase_space(directory_phsp, filename):
    histories_merged, reached_merged, scored_merged, nb_gamma_merged, min_ke_gamma_merged, max_ke_gamma_merged = get_attributes_for_merged_header(directory_phsp)
    header = create_phsp_from_header_template(histories=str(histories_merged),
                                              reached=str(reached_merged),
                                              scored=str(scored_merged),
                                              nb_gamma=str(nb_gamma_merged),
                                              min_ke_gamma=str(min_ke_gamma_merged),
                                              max_ke_gamma=str(max_ke_gamma_merged))
    save_topas_parameters_to_file(header, filename)


def merged_phsp_iodine125_onco_seed(directory_phsp, filename_phsp, clean_temporal_phsp_files=False):
    filename_header = os.path.join(directory_phsp, filename_phsp+'.header')
    filename_phsp = os.path.join(directory_phsp, filename_phsp+'.phsp')
    phase_space_cylinder, phase_space_cap_left, phase_space_cap_right = get_phase_space_paths(directory_phsp)

    create_header_for_merged_phase_space(directory_phsp, filename_header)

    os.system('cat {phsp_cap_l} {phsp_cap_r} >> {phsp_cyl}'.format(phsp_cap_l=phase_space_cap_left+'.phsp',
                                                                   phsp_cap_r=phase_space_cap_right+'.phsp',
                                                                   phsp_cyl=phase_space_cylinder+'.phsp'))

    os.rename(phase_space_cylinder+'.phsp', filename_phsp)

    if clean_temporal_phsp_files:
        os.remove(phase_space_cylinder+'.header')
        os.remove(phase_space_cap_left+'.header')
        os.remove(phase_space_cap_right+'.header')
        os.remove(phase_space_cap_left+'.phsp')
        os.remove(phase_space_cap_right+'.phsp')


# directory_phsp = '/Users/fberumen/Documents/topas_workdir/templates/phsp'
# filename_phsp = 'phase_space_test_1'
# merged_phsp_iodine125_onco_seed(directory_phsp, filename_phsp, clean_temporal_phsp_files=True)



