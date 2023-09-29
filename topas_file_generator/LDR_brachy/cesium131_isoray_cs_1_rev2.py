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

MATERIALS = """
##### MATERIAL DEFINITION #####
sv:Ma/PurePyrex/Components = 8 "Silicon" "Titanium" "Aluminum" "Boron" "Magnesium" "Calcium" "Sodium" "Oxygen"
uv:Ma/PurePyrex/Fractions  = 8 0.2629625 0.0311625 0.0170625 0.0384625 0.0132625 0.0297625 0.1272625 0.4800625 
d:Ma/PurePyrex/Density     = 2.4 g/cm3

sv:Ma/RadioactivePyrex/Components = 9 "Silicon" "Titanium" "Aluminum" "Boron" "Magnesium" "Calcium" "Sodium" "Oxygen" "Caesium"
uv:Ma/RadioactivePyrex/Fractions  = 9 0.2618 0.03 0.0159 0.0373 0.0121 0.0286 0.1261 0.4789 0.0093
d:Ma/RadioactivePyrex/Density     = 2.4 g/cm3

sv:Ma/ArgonGas/Components = 1 "Argon"
uv:Ma/ArgonGas/Fractions  = 1 1
d:Ma/ArgonGas/Density     = 1.784 mg/cm3
"""

SEED_GEOMETRY_WITH_INDEX = Template("""
s:Ge/IsoRaySeed${index}/Type              = "Group"
s:Ge/IsoRaySeed${index}/Parent            = "World"
d:Ge/IsoRaySeed${index}/TransX            = ${trans_x}
d:Ge/IsoRaySeed${index}/TransY            = ${trans_y}
d:Ge/IsoRaySeed${index}/TransZ            = ${trans_z}
d:Ge/IsoRaySeed${index}/RotX              = ${rot_x}
d:Ge/IsoRaySeed${index}/RotY              = ${rot_y}
d:Ge/IsoRaySeed${index}/RotZ              = ${rot_z}
b:Ge/IsoRaySeed${index}/IsParallel        = "True"
s:Ge/IsoRaySeed${index}/ParallelWorldName = "SeedsWorld"


#=====================
#Cylinder of Titanium
#=====================

s:Ge/TitaniumCylinder${index}/Type         = "TsCylinder"
s:Ge/TitaniumCylinder${index}/Parent       = "IsoRaySeed${index}"
s:Ge/TitaniumCylinder${index}/Material     = "G4_Ti"
d:Ge/TitaniumCylinder${index}/RMin         = 0. mm
d:Ge/TitaniumCylinder${index}/RMax         = 0.415 mm
d:Ge/TitaniumCylinder${index}/SPhi         = 0. deg
d:Ge/TitaniumCylinder${index}/DPhi         = 360. deg
d:Ge/TitaniumCylinder${index}/HL           = 2.26 mm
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
#Argon filling
#====================

s:Ge/ArgonFilling${index}/Type         = "TsCylinder"
s:Ge/ArgonFilling${index}/Parent       = "TitaniumCylinder${index}"
s:Ge/ArgonFilling${index}/Material     = "ArgonGas"
d:Ge/ArgonFilling${index}/RMin         = 0. mm
d:Ge/ArgonFilling${index}/RMax         = 0.355 mm
d:Ge/ArgonFilling${index}/SPhi         = 0. deg
d:Ge/ArgonFilling${index}/DPhi         = 360. deg
d:Ge/ArgonFilling${index}/HL           = 2.16 mm
d:Ge/ArgonFilling${index}/TransX       = 0. mm
d:Ge/ArgonFilling${index}/TransY       = 0. mm
d:Ge/ArgonFilling${index}/TransZ       = 0. mm
d:Ge/ArgonFilling${index}/RotX         = 0. deg
d:Ge/ArgonFilling${index}/RotY         = 0. deg
d:Ge/ArgonFilling${index}/RotZ         = 0. deg
s:Ge/ArgonFilling${index}/DrawingStyle = "FullWireFrame"
s:Ge/ArgonFilling${index}/Color        = "yellow"
b:Ge/ArgonFilling${index}/IsParallel   = "True"
s:Ge/ArgonFilling${index}/ParallelWorldName = "SeedsWorld"

#====================
#Gold cylinder
#====================

s:Ge/GoldCylinder${index}/Type         = "TsCylinder"
s:Ge/GoldCylinder${index}/Parent       = "ArgonFilling${index}"
s:Ge/GoldCylinder${index}/Material     = "G4_Au"
d:Ge/GoldCylinder${index}/RMin         = 0. mm
d:Ge/GoldCylinder${index}/RMax         = 0.125 mm
d:Ge/GoldCylinder${index}/SPhi         = 0. deg
d:Ge/GoldCylinder${index}/DPhi         = 360. deg
d:Ge/GoldCylinder${index}/HL           = 2 mm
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

#====================
#Pure Pyrex housing
#====================

s:Ge/PurePyrexHousing${index}/Type         = "TsCylinder"
s:Ge/PurePyrexHousing${index}/Parent       = "ArgonFilling${index}"
s:Ge/PurePyrexHousing${index}/Material     = "PurePyrex"
d:Ge/PurePyrexHousing${index}/RMin         = 0.15 mm
d:Ge/PurePyrexHousing${index}/RMax         = 0.2 mm
d:Ge/PurePyrexHousing${index}/SPhi         = 0. deg
d:Ge/PurePyrexHousing${index}/DPhi         = 360. deg
d:Ge/PurePyrexHousing${index}/HL           = 2 mm
d:Ge/PurePyrexHousing${index}/TransX       = 0. mm
d:Ge/PurePyrexHousing${index}/TransY       = 0. mm
d:Ge/PurePyrexHousing${index}/TransZ       = 0. mm
d:Ge/PurePyrexHousing${index}/RotX         = 0. deg
d:Ge/PurePyrexHousing${index}/RotY         = 0. deg
d:Ge/PurePyrexHousing${index}/RotZ         = 0. deg
s:Ge/PurePyrexHousing${index}/DrawingStyle = "FullWireFrame"
s:Ge/PurePyrexHousing${index}/Color        = "purple"
b:Ge/PurePyrexHousing${index}/IsParallel   = "True"
s:Ge/PurePyrexHousing${index}/ParallelWorldName = "SeedsWorld"

#==========================
#Radioactive Pyrex cylinder
#==========================

s:Ge/RadioactivePyrexCylinder${index}/Type         = "TsCylinder"
s:Ge/RadioactivePyrexCylinder${index}/Parent       = "ArgonFilling${index}"
s:Ge/RadioactivePyrexCylinder${index}/Material     = "RadioactivePyrex"
d:Ge/RadioactivePyrexCylinder${index}/RMin         = 0.15 mm
d:Ge/RadioactivePyrexCylinder${index}/RMax         = 0.31 mm
d:Ge/RadioactivePyrexCylinder${index}/SPhi         = 0. deg
d:Ge/RadioactivePyrexCylinder${index}/DPhi         = 360. deg
d:Ge/RadioactivePyrexCylinder${index}/HL           = 2 mm
d:Ge/RadioactivePyrexCylinder${index}/TransX       = 0. mm
d:Ge/RadioactivePyrexCylinder${index}/TransY       = 0. mm
d:Ge/RadioactivePyrexCylinder${index}/TransZ       = 0. mm
d:Ge/RadioactivePyrexCylinder${index}/RotX         = 0. deg
d:Ge/RadioactivePyrexCylinder${index}/RotY         = 0. deg
d:Ge/RadioactivePyrexCylinder${index}/RotZ         = 0. deg
s:Ge/RadioactivePyrexCylinder${index}/DrawingStyle = "FullWireFrame"
s:Ge/RadioactivePyrexCylinder${index}/Color        = "green"
b:Ge/RadioactivePyrexCylinder${index}/IsParallel   = "True"
s:Ge/RadioactivePyrexCylinder${index}/ParallelWorldName = "SeedsWorld"
""")

SEED_EXTRA_PARAMETERS_NO_INDEX = """
sv:Ph/Default/LayeredMassGeometryWorlds = 1 "SeedsWorld"
"""


VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
##### SOURCE #####
s:So/ActiveSource${index}/Type                       = "Volumetric"
s:So/ActiveSource${index}/Component                  = "RadioactivePyrexCylinder${index}"
s:So/ActiveSource${index}/ActiveMaterial             = "RadioactivePyrex"
s:So/ActiveSource${index}/BeamParticle               = "gamma"
b:So/ActiveSource${index}/RecursivelyIncludeChildren = "T"
s:So/ActiveSource${index}/BeamEnergySpectrumType     = "Discrete"
i:So/ActiveSource${index}/MaxNumberOfPointsToSample  = 100000000
ic:So/ActiveSource${index}/NumberOfHistoriesInRun    = ${histories_per_seed}

##### SPECTRUM #####
dv:So/ActiveSource${index}/BeamEnergySpectrumValues = 6 4.11 29.461 29.782 33.562 33.624 34.419 keV
uv:So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 6 0.086 0.211 0.389 0.0363 0.0702 0.0213
uv:So/ActiveSource${index}/BeamEnergySpectrumWeights = 1.228803146 * So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")


def volumetric_source(histories_per_seed,index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(histories_per_seed,index):
    return "\nphsp for this source model needs to be implemented" + str(index)


def cesium131_isoray_cs1_rev2_multiseed(number_of_seeds, positions_in_cm_x, positions_in_cm_y, positions_in_cm_z, histories_per_seed = '100', phsp = False):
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

        return MATERIALS + geometry_parameters_multiseed_with_index + phsp_sources + SEED_EXTRA_PARAMETERS_NO_INDEX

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

        return MATERIALS + geometry_parameters_multiseed_with_index + volumetric_sources + SEED_EXTRA_PARAMETERS_NO_INDEX


