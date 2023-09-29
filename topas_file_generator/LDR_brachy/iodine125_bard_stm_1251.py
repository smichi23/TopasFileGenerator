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

SEED_GEOMETRY_WITH_INDEX = Template("""
##### GROUP COMPONENT #####
s:Ge/BardSTMSeed${index}/Type              = "Group"
s:Ge/BardSTMSeed${index}/Parent            = "World"
d:Ge/BardSTMSeed${index}/TransX            = ${trans_x}
d:Ge/BardSTMSeed${index}/TransY            = ${trans_y}
d:Ge/BardSTMSeed${index}/TransZ            = ${trans_z}
d:Ge/BardSTMSeed${index}/RotX              = ${rot_x}
d:Ge/BardSTMSeed${index}/RotY              = ${rot_y}
d:Ge/BardSTMSeed${index}/RotZ              = ${rot_z}
b:Ge/BardSTMSeed${index}/IsParallel        = "True"
s:Ge/BardSTMSeed${index}/ParallelWorldName = "SeedsWorld"

#=====================
#Cylinder of Titanium
#=====================
s:Ge/TitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/TitaniumCylinder${index}/Parent       = "BardSTMSeed${index}"
s:Ge/TitaniumCylinder${index}/Material     = "G4_Ti"
d:Ge/TitaniumCylinder${index}/RMin         = 0. mm
d:Ge/TitaniumCylinder${index}/RMax         = 0.405 mm
d:Ge/TitaniumCylinder${index}/SPhi         = 180. deg
d:Ge/TitaniumCylinder${index}/DPhi         = 360. deg
d:Ge/TitaniumCylinder${index}/HL           = 2.275 mm
d:Ge/TitaniumCylinder${index}/TransX       = 0. mm
d:Ge/TitaniumCylinder${index}/TransY       = 0. mm
d:Ge/TitaniumCylinder${index}/TransZ       = 0. mm
d:Ge/TitaniumCylinder${index}/RotX         = 0. deg
d:Ge/TitaniumCylinder${index}/RotY         = 0. deg
d:Ge/TitaniumCylinder${index}/RotZ         = 0. deg
s:Ge/TitaniumCylinder${index}/Color        = "blue"
s:Ge/TitaniumCylinder${index}/DrawingStyle = "FullWireFrame"
b:Ge/TitaniumCylinder${index}/IsParallel   = "True"
s:Ge/TitaniumCylinder${index}/ParallelWorldName = "SeedsWorld"

#====================
#Dry Air cylinder
#====================
s:Ge/DryAirCylinder${index}/Type         = "TsCylinder"
s:Ge/DryAirCylinder${index}/Parent       = "TitaniumCylinder${index}"
s:Ge/DryAirCylinder${index}/Material     = "G4_AIR"
d:Ge/DryAirCylinder${index}/RMin         = 0. mm
d:Ge/DryAirCylinder${index}/RMax         = 0.325 mm
d:Ge/DryAirCylinder${index}/SPhi         = 0. deg
d:Ge/DryAirCylinder${index}/DPhi         = 360. deg
d:Ge/DryAirCylinder${index}/HL           = 2.145 mm
d:Ge/DryAirCylinder${index}/TransX       = 0. mm
d:Ge/DryAirCylinder${index}/TransY       = 0. mm
d:Ge/DryAirCylinder${index}/TransZ       = 0. mm
d:Ge/DryAirCylinder${index}/RotX         = 0. deg
d:Ge/DryAirCylinder${index}/RotY         = 0. deg
d:Ge/DryAirCylinder${index}/RotZ         = 0. deg
s:Ge/DryAirCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/DryAirCylinder${index}/Color        = "white"
b:Ge/DryAirCylinder${index}/IsParallel   = "True"
s:Ge/DryAirCylinder${index}/ParallelWorldName = "SeedsWorld"

#====================
#Iodine cylinder
#====================
s:Ge/IodineCylinder${index}/Type         = "TsCylinder"
s:Ge/IodineCylinder${index}/Parent       = "DryAirCylinder${index}"
s:Ge/IodineCylinder${index}/Material     = "G4_I"
d:Ge/IodineCylinder${index}/RMin         = 0. mm
d:Ge/IodineCylinder${index}/RMax         = 0.259417 mm
d:Ge/IodineCylinder${index}/SPhi         = 0. deg
d:Ge/IodineCylinder${index}/DPhi         = 360. deg
d:Ge/IodineCylinder${index}/HL           = 1.909417 mm
d:Ge/IodineCylinder${index}/TransX       = 0. mm
d:Ge/IodineCylinder${index}/TransY       = 0. mm
d:Ge/IodineCylinder${index}/TransZ       = 0. mm
d:Ge/IodineCylinder${index}/RotX         = 0. deg
d:Ge/IodineCylinder${index}/RotY         = 0. deg
d:Ge/IodineCylinder${index}/RotZ         = 0. deg
s:Ge/IodineCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/IodineCylinder${index}/Color        = "yellow"
b:Ge/IodineCylinder${index}/IsParallel   = "True"
s:Ge/IodineCylinder${index}/ParallelWorldName = "SeedsWorld"

#====================
#Copper cylinder
#====================
s:Ge/CopperCylinder${index}/Type         = "TsCylinder"
s:Ge/CopperCylinder${index}/Parent       = "IodineCylinder${index}"
s:Ge/CopperCylinder${index}/Material     = "G4_Cu"
d:Ge/CopperCylinder${index}/RMin         = 0. mm
d:Ge/CopperCylinder${index}/RMax         = 0.2594 mm
d:Ge/CopperCylinder${index}/SPhi         = 0. deg
d:Ge/CopperCylinder${index}/DPhi         = 360. deg
d:Ge/CopperCylinder${index}/HL           = 1.9094 mm
d:Ge/CopperCylinder${index}/TransX       = 0. mm
d:Ge/CopperCylinder${index}/TransY       = 0. mm
d:Ge/CopperCylinder${index}/TransZ       = 0. mm
d:Ge/CopperCylinder${index}/RotX         = 0. deg
d:Ge/CopperCylinder${index}/RotY         = 0. deg
d:Ge/CopperCylinder${index}/RotZ         = 0. deg
s:Ge/CopperCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/CopperCylinder${index}/Color        = "brown"
b:Ge/CopperCylinder${index}/IsParallel   = "True"
s:Ge/CopperCylinder${index}/ParallelWorldName = "SeedsWorld"

#====================
#Nickel cylinder
#====================
s:Ge/NickelCylinder${index}/Type         = "TsCylinder"
s:Ge/NickelCylinder${index}/Parent       = "CopperCylinder${index}"
s:Ge/NickelCylinder${index}/Material     = "G4_Ni"
d:Ge/NickelCylinder${index}/RMin         = 0. mm
d:Ge/NickelCylinder${index}/RMax         = 0.2569 mm
d:Ge/NickelCylinder${index}/SPhi         = 0. deg
d:Ge/NickelCylinder${index}/DPhi         = 360. deg
d:Ge/NickelCylinder${index}/HL           = 1.9069 mm
d:Ge/NickelCylinder${index}/TransX       = 0. mm
d:Ge/NickelCylinder${index}/TransY       = 0. mm
d:Ge/NickelCylinder${index}/TransZ       = 0. mm
d:Ge/NickelCylinder${index}/RotX         = 0. deg
d:Ge/NickelCylinder${index}/RotY         = 0. deg
d:Ge/NickelCylinder${index}/RotZ         = 0. deg
s:Ge/NickelCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/NickelCylinder${index}/Color        = "grey"
b:Ge/NickelCylinder${index}/IsParallel   = "True"
s:Ge/NickelCylinder${index}/ParallelWorldName = "SeedsWorld"

#====================
#Aluminium cylinder
#====================
s:Ge/AluminiumCylinder${index}/Type         = "TsCylinder"
s:Ge/AluminiumCylinder${index}/Parent       = "NickelCylinder${index}"
s:Ge/AluminiumCylinder${index}/Material     = "G4_Al"
d:Ge/AluminiumCylinder${index}/RMin         = 0. mm
d:Ge/AluminiumCylinder${index}/RMax         = 0.255 mm
d:Ge/AluminiumCylinder${index}/SPhi         = 0. deg
d:Ge/AluminiumCylinder${index}/DPhi         = 360. deg
d:Ge/AluminiumCylinder${index}/HL           = 1.905 mm
d:Ge/AluminiumCylinder${index}/TransX       = 0. mm
d:Ge/AluminiumCylinder${index}/TransY       = 0. mm
d:Ge/AluminiumCylinder${index}/TransZ       = 0. mm
d:Ge/AluminiumCylinder${index}/RotX         = 0. deg
d:Ge/AluminiumCylinder${index}/RotY         = 0. deg
d:Ge/AluminiumCylinder${index}/RotZ         = 0. deg
s:Ge/AluminiumCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/AluminiumCylinder${index}/Color        = "purple"
b:Ge/AluminiumCylinder${index}/IsParallel   = "True"
s:Ge/AluminiumCylinder${index}/ParallelWorldName = "SeedsWorld"

#====================
#Gold cylinder
#====================
s:Ge/GoldCylinder${index}/Type         = "TsCylinder"
s:Ge/GoldCylinder${index}/Parent       = "AluminiumCylinder${index}"
s:Ge/GoldCylinder${index}/Material     = "G4_Au"
d:Ge/GoldCylinder${index}/RMin         = 0. mm
d:Ge/GoldCylinder${index}/RMax         = 0.09 mm
d:Ge/GoldCylinder${index}/SPhi         = 0. deg
d:Ge/GoldCylinder${index}/DPhi         = 360. deg
d:Ge/GoldCylinder${index}/HL           = 1.905 mm
d:Ge/GoldCylinder${index}/TransX       = 0. mm
d:Ge/GoldCylinder${index}/TransY       = 0. mm
d:Ge/GoldCylinder${index}/TransZ       = 0. mm
d:Ge/GoldCylinder${index}/RotX         = 0. deg
d:Ge/GoldCylinder${index}/RotY         = 0. deg
d:Ge/GoldCylinder${index}/RotZ         = 0. deg
s:Ge/GoldCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/GoldCylinder${index}/Color        = "red"
b:Ge/GoldCylinder${index}/IsParallel   = "True"
s:Ge/GoldCylinder${index}/ParallelWorldName = "SeedsWorld"
""")

SEED_EXTRA_PARAMETERS_NO_INDEX = """
sv:Ph/Default/LayeredMassGeometryWorlds = 1 "SeedsWorld"
"""

VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
##### SOURCE #####
s:So/ActiveSource${index}/Type                       = "Volumetric"
s:So/ActiveSource${index}/Component                  = "IodineCylinder${index}"
s:So/ActiveSource${index}/ActiveMaterial             = "G4_I"
s:So/ActiveSource${index}/BeamParticle               = "gamma"
b:So/ActiveSource${index}/RecursivelyIncludeChildren = "T"
s:So/ActiveSource${index}/BeamEnergySpectrumType     = "Discrete"
i:So/ActiveSource${index}/MaxNumberOfPointsToSample  = 1000000000
ic:So/ActiveSource${index}/NumberOfHistoriesInRun    = ${histories_per_seed}

##### SPECTRUM
dv:So/ActiveSource${index}/BeamEnergySpectrumValues = 7 3.77 27.202 27.472 30.944 30.995 31.704 35.3922 keV
uv:So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 7 0.149 0.401 0.740 0.0683 0.132 0.0380 0.0668
uv:So/ActiveSource${index}/BeamEnergySpectrumWeights = 0.6269199 * So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")


def volumetric_source(histories_per_seed,index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(histories_per_seed,index):
    return "\nphsp for this source model needs to be implemented" + str(index)


def iodine125_bard_stm_1251_multiseed(number_of_seeds, positions_in_cm_x, positions_in_cm_y, positions_in_cm_z, histories_per_seed = '100', phsp = False):
    geometry_parameters_multiseed_with_index = ''
    if phsp:
        phsp_sources = ''
        for index in range(number_of_seeds):
            phsp_sources += phsp_source(histories_per_seed, index)
            geometry_parameters_multiseed_with_index += SEED_GEOMETRY_WITH_INDEX.substitute(index=index,
                                                                                            trans_x=str(positions_in_cm_x[index])+' cm',
                                                                                            trans_y=str(positions_in_cm_y[index])+' cm',
                                                                                            trans_z=str(positions_in_cm_z[index])+' cm',
                                                                                            rot_x='0.0 deg',
                                                                                            rot_y='0.0 deg',
                                                                                            rot_z='0.0 deg')

        return geometry_parameters_multiseed_with_index + phsp_sources + SEED_EXTRA_PARAMETERS_NO_INDEX

    else:
        volumetric_sources = ''
        for index in range(number_of_seeds):
            volumetric_sources += volumetric_source(histories_per_seed,index)
            geometry_parameters_multiseed_with_index += SEED_GEOMETRY_WITH_INDEX.substitute(index=index,
                                                                                            trans_x=str(positions_in_cm_x[index])+' cm',
                                                                                            trans_y=str(positions_in_cm_y[index])+' cm',
                                                                                            trans_z=str(positions_in_cm_z[index])+' cm',
                                                                                            rot_x='0.0 deg',
                                                                                            rot_y='0.0 deg',
                                                                                            rot_z='0.0 deg')

        return geometry_parameters_multiseed_with_index + volumetric_sources + SEED_EXTRA_PARAMETERS_NO_INDEX


