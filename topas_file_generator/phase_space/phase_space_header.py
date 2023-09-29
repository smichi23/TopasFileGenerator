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

from string import Template
from topas_file_generator.general_parameters_commands.save_topas_file import *
import os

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


def create_header_from_template(directory, filename, histories, reached, scored, nb_gamma, min_ke_gamma, max_ke_gamma):
    header = PHASE_SPACE_HEADER_TEMPLATE.substitute(histories=histories,
                                                    reached=reached,
                                                    scored=scored,
                                                    nb_gamma=nb_gamma,
                                                    min_ke_gamma=min_ke_gamma,
                                                    max_ke_gamma=max_ke_gamma)
    save_parameters_to_file(header, os.path.join(directory, filename))
    return


def decompose_file_in_lines(filename):
    file_in_lines = []
    with open(filename, 'rt') as file:
        for line in file:
            file_in_lines.append(line)
    return file_in_lines


def get_attributes_from_header_file(filename):
    file_in_lines = decompose_file_in_lines(filename)
    original_histories = int(file_in_lines[2].split(" ")[4])
    original_histories_that_reached_phase_space = int(file_in_lines[3].split(" ")[8])
    scored_particles = int(file_in_lines[4].split(" ")[4])
    nb_of_gamma = int(file_in_lines[19].split(" ")[3])
    min_kinetic_energy_of_gamma = float(file_in_lines[21].split(" ")[5])
    max_kinetic_energy_of_gamma = float(file_in_lines[23].split(" ")[5])
    return original_histories, original_histories_that_reached_phase_space, scored_particles, nb_of_gamma, min_kinetic_energy_of_gamma, max_kinetic_energy_of_gamma

