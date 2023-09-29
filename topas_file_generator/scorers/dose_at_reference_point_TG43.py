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

VOXEL_AT_1CM_GEOMETRY = """
##### VOXEL GEOMETRY #####
s:Ge/VoxelAt1cm/Type   = "TsBox"
s:Ge/VoxelAt1cm/Parent = "World"
d:Ge/VoxelAt1cm/HLX    = 0.05 mm
d:Ge/VoxelAt1cm/HLY    = 0.05 mm
d:Ge/VoxelAt1cm/HLZ    = 0.05 mm
d:Ge/VoxelAt1cm/TransY = 1 cm
b:Ge/VoxelAt1cm/IsParallel = "True"
"""

RING_AT_1CM_GEOMETRY = """
##### RING GEOMETRY #####
s:Ge/RingAt1cm/Type     = "TsCylinder"
s:Ge/RingAt1cm/Parent   = "World"
s:Ge/RingAt1cm/Material = "G4_WATER"
d:Ge/RingAt1cm/RMin     = 0.995 cm
d:Ge/RingAt1cm/RMax     = 1.005 cm
d:Ge/RingAt1cm/HL       = 0.005 cm
d:Ge/RingAt1cm/SPhi     = 0. deg
d:Ge/RingAt1cm/DPhi     = 360. deg
"""


TLE_SCORER_AT_REFERENCE_POINT_TG43 = Template("""
s:Sc/ScorerAt1cm/Quantity   = "TrackLengthEstimator"
s:Sc/ScorerAt1cm/InputFile  = ${mu_en_filename}
s:Sc/ScorerAt1cm/Component  = ${component}
sv:Sc/ScorerAt1cm/Report    = 2 "Mean" "Standard_Deviation"
s:Sc/ScorerAt1cm/OutputType = "csv"
s:Sc/ScorerAt1cm/OutputFile = ${output_filename}
s:Sc/ScorerAt1cm/IfOutputFileAlreadyExists  = "Increment"
sv:Sc/ScorerAt1cm/OnlyIncludeParticlesNamed = 1 "gamma"
d:Sc/ScorerAt1cm/OnlyIncludeParticlesWithInitialKEAbove = ${low_energy_cutoff}
""")

TOPAS_DoseToMedium_SCORER_AT_REFERENCE_POINT_TG43 = Template("""
s:Sc/ScorerAt1cm/Quantity   = "DoseToMedium"
s:Sc/ScorerAt1cm/Component  = ${component}
sv:Sc/ScorerAt1cm/Report    = 2 "Mean" "Standard_Deviation"
s:Sc/ScorerAt1cm/OutputType = "csv"
s:Sc/ScorerAt1cm/OutputFile = ${output_filename}
s:Sc/ScorerAt1cm/IfOutputFileAlreadyExists  = "Increment"
sv:Sc/ScorerAt1cm/OnlyIncludeParticlesNamed = 1 "gamma"
d:Sc/ScorerAt1cm/OnlyIncludeParticlesWithInitialKEAbove = ${low_energy_cutoff}
""")


def tle_scorer_at_reference_point (component, low_energy_cutoff, mu_en_filename, output_filename):
    return TLE_SCORER_AT_REFERENCE_POINT_TG43.substitute(component=component, low_energy_cutoff=low_energy_cutoff, mu_en_filename=mu_en_filename, output_filename=output_filename)


def topas_dosetomedium_scorer_at_reference_point (component, low_energy_cutoff, output_filename):
    return TOPAS_DoseToMedium_SCORER_AT_REFERENCE_POINT_TG43.substitute(component=component, low_energy_cutoff=low_energy_cutoff, output_filename=output_filename)


def dose_at_reference_point_scorer_and_geometry_TG43 (low_energy_cutoff='5.0 keV',
                                                      mu_en_filename='"Muen.dat"',
                                                      output_filename='"dose_at_reference_point"',
                                                      scorer='TLE',
                                                      scorer_geometry='voxel'):
    if scorer_geometry == 'ring':
        if scorer == 'DTM':
            return RING_AT_1CM_GEOMETRY + topas_dosetomedium_scorer_at_reference_point(component='"RingAt1cm"',
                                                                                       low_energy_cutoff=low_energy_cutoff,
                                                                                       output_filename=output_filename)

        else:
            return RING_AT_1CM_GEOMETRY + tle_scorer_at_reference_point(component='"RingAt1cm"',
                                                                        low_energy_cutoff=low_energy_cutoff,
                                                                        mu_en_filename=mu_en_filename,
                                                                        output_filename=output_filename)

    else:
        if scorer == 'DTM':
            return VOXEL_AT_1CM_GEOMETRY + topas_dosetomedium_scorer_at_reference_point(component='"VoxelAt1cm"',
                                                                                        low_energy_cutoff=low_energy_cutoff,
                                                                                        output_filename=output_filename)

        else:
            return VOXEL_AT_1CM_GEOMETRY + tle_scorer_at_reference_point(component='"VoxelAt1cm"',
                                                                         low_energy_cutoff=low_energy_cutoff,
                                                                         mu_en_filename=mu_en_filename,
                                                                         output_filename=output_filename)


# print(dose_at_reference_point_scorer_and_geometry_TG43(scorer='TLE',scorer_geometry='ring'))

