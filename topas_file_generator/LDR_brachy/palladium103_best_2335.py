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
##### MATERIAL DEFINITION ######
sv:Ma/MatPolymer/Components = 4 "Carbon" "Hydrogen" "Oxygen" "Nitrogen"
uv:Ma/MatPolymer/Fractions  = 4 0.8973 0.0785 0.0168 0.0074
d:Ma/MatPolymer/Density     = 1.0 g/cm3
"""

SEED_GEOMETRY_WITH_INDEX = Template("""
s:Ge/Best2335Seed${index}/Type   = "Group"
s:Ge/Best2335Seed${index}/Parent = "World"
d:Ge/Best2335Seed${index}/TransX = ${trans_x}
d:Ge/Best2335Seed${index}/TransY = ${trans_y}
d:Ge/Best2335Seed${index}/TransZ = ${trans_z}
d:Ge/Best2335Seed${index}/RotX   = ${rot_x}
d:Ge/Best2335Seed${index}/RotY   = ${rot_y}
d:Ge/Best2335Seed${index}/RotZ   = ${rot_z}

####### SHIELDING
s:Ge/Seed${index}/Type              = "Group"
s:Ge/Seed${index}/Parent            = "Best2335Seed${index}"
b:Ge/Seed${index}/IsParallel        = "True"
s:Ge/Seed${index}/ParallelWorldName = "SeedsWorld"

##### TITANIUM TUBE
s:Ge/TitaniumTube${index}/Type         = "TsCylinder"
s:Ge/TitaniumTube${index}/Material     = "Titanium"
s:Ge/TitaniumTube${index}/Parent       = "Seed${index}"
d:Ge/TitaniumTube${index}/RMin         = 0 mm
d:Ge/TitaniumTube${index}/RMax         = 0.4 mm
d:Ge/TitaniumTube${index}/HL           = 2.1 mm
d:Ge/TitaniumTube${index}/SPhi         = 0. deg
d:Ge/TitaniumTube${index}/DPhi         = 360. deg
s:Ge/TitaniumTube${index}/Color        = "transparent1"
s:Ge/TitaniumTube${index}/DrawingStyle = "Solid"
b:Ge/TitaniumTube${index}/IsParallel        = "True"
s:Ge/TitaniumTube${index}/ParallelWorldName = "SeedsWorld"

##### TITANIUM CAP L
s:Ge/TitaniumCapL${index}/Type         = "TsSphere"
s:Ge/TitaniumCapL${index}/Material     = "Titanium"
s:Ge/TitaniumCapL${index}/Parent       = "Seed${index}"
d:Ge/TitaniumCapL${index}/RMin         = 0. mm
d:Ge/TitaniumCapL${index}/RMax         = 0.4 mm
d:Ge/TitaniumCapL${index}/SPhi         = 0. deg
d:Ge/TitaniumCapL${index}/DPhi         = 360. deg
d:Ge/TitaniumCapL${index}/STheta       = 0. deg
d:Ge/TitaniumCapL${index}/DTheta       = 90. deg
d:Ge/TitaniumCapL${index}/TransZ       = 2.1 mm
s:Ge/TitaniumCapL${index}/DrawingStyle = "Solid"
s:Ge/TitaniumCapL${index}/Color        = "transparent1"
b:Ge/TitaniumCapL${index}/IsParallel        = "True"
s:Ge/TitaniumCapL${index}/ParallelWorldName = "SeedsWorld"

##### TITANIUM CAP R
s:Ge/TitaniumCapR${index}/Type         = "TsSphere"
s:Ge/TitaniumCapR${index}/Material     = "Titanium"
s:Ge/TitaniumCapR${index}/Parent       = "Seed${index}"
d:Ge/TitaniumCapR${index}/RMin         = 0. mm
d:Ge/TitaniumCapR${index}/RMax         = 0.4 mm
d:Ge/TitaniumCapR${index}/SPhi         = 0. deg
d:Ge/TitaniumCapR${index}/DPhi         = 360. deg
d:Ge/TitaniumCapR${index}/STheta       = 90. deg
d:Ge/TitaniumCapR${index}/DTheta       = 180. deg
d:Ge/TitaniumCapR${index}/TransZ       = -2.1 mm
s:Ge/TitaniumCapR${index}/DrawingStyle = "Solid"
s:Ge/TitaniumCapR${index}/Color        = "transparent1"
b:Ge/TitaniumCapR${index}/IsParallel        = "True"
s:Ge/TitaniumCapR${index}/ParallelWorldName = "SeedsWorld"

##### AIR TUBE
s:Ge/AirTube${index}/Type         = "TsCylinder"
s:Ge/AirTube${index}/Material     = "Air"
s:Ge/AirTube${index}/Parent       = "TitaniumTube${index}"
d:Ge/AirTube${index}/RMin         = 0 mm
d:Ge/AirTube${index}/RMax         = 0.32 mm
d:Ge/AirTube${index}/HL           = 2.1 mm
d:Ge/AirTube${index}/SPhi         = 0. deg
d:Ge/AirTube${index}/DPhi         = 360. deg
s:Ge/AirTube${index}/Color        = "transparent2"
s:Ge/AirTube${index}/DrawingStyle = "Solid"
b:Ge/AirTube${index}/IsParallel        = "True"
s:Ge/AirTube${index}/ParallelWorldName = "SeedsWorld"

##### AIR CAP L
s:Ge/AirCapL${index}/Type         = "TsSphere"
s:Ge/AirCapL${index}/Material     = "Air"
s:Ge/AirCapL${index}/Parent       = "TitaniumCapL${index}"
d:Ge/AirCapL${index}/RMin         = 0. mm
d:Ge/AirCapL${index}/RMax         = 0.32 mm
d:Ge/AirCapL${index}/SPhi         = 0. deg
d:Ge/AirCapL${index}/DPhi         = 360. deg
d:Ge/AirCapL${index}/STheta       = 0. deg
d:Ge/AirCapL${index}/DTheta       = 90. deg
s:Ge/AirCapL${index}/DrawingStyle = "Solid"
s:Ge/AirCapL${index}/Color        = "transparent2"
b:Ge/AirCapL${index}/IsParallel        = "True"
s:Ge/AirCapL${index}/ParallelWorldName = "SeedsWorld"

##### AIR CAP R
s:Ge/AirCapR${index}/Type         = "TsSphere"
s:Ge/AirCapR${index}/Material     = "Air"
s:Ge/AirCapR${index}/Parent       = "TitaniumCapR${index}"
d:Ge/AirCapR${index}/RMin         = 0. mm
d:Ge/AirCapR${index}/RMax         = 0.32 mm
d:Ge/AirCapR${index}/SPhi         = 0. deg
d:Ge/AirCapR${index}/DPhi         = 360. deg
d:Ge/AirCapR${index}/STheta       = 90. deg
d:Ge/AirCapR${index}/DTheta       = 180. deg
s:Ge/AirCapR${index}/DrawingStyle = "Solid"
s:Ge/AirCapR${index}/Color        = "transparent2"
b:Ge/AirCapR${index}/IsParallel        = "True"
s:Ge/AirCapR${index}/ParallelWorldName = "SeedsWorld"

##### TUNGSTEN MARKER
s:Ge/Marker${index}/Type         = "TsCylinder"
s:Ge/Marker${index}/Material     = "G4_W"
s:Ge/Marker${index}/Parent       = "AirTube${index}"
d:Ge/Marker${index}/RMin         = 0 mm
d:Ge/Marker${index}/RMax         = 0.25 mm
d:Ge/Marker${index}/HL           = 0.6 mm
d:Ge/Marker${index}/SPhi         = 0. deg
d:Ge/Marker${index}/DPhi         = 360. deg
s:Ge/Marker${index}/Color        = "blue"
s:Ge/Marker${index}/DrawingStyle = "Solid"
b:Ge/Marker${index}/IsParallel        = "True"
s:Ge/Marker${index}/ParallelWorldName = "SeedsWorld"

###### ACTIVE SOURCE
s:Ge/ActiveSource${index}/Type              = "Group"
s:Ge/ActiveSource${index}/Parent            = "Best2335Seed${index}"
b:Ge/ActiveSource${index}/IsParallel        = "True"
s:Ge/ActiveSource${index}/ParallelWorldName = "ActiveSourceWorld"

##### SPHERICAL POLYMER 1
s:Ge/Sphere1${index}/Type         = "TsSphere"
s:Ge/Sphere1${index}/Material     = "G4_Pd"
s:Ge/Sphere1${index}/Parent       = "ActiveSource${index}"
d:Ge/Sphere1${index}/RMin         = 0. mm
d:Ge/Sphere1${index}/RMax         = 0.2801 mm 
d:Ge/Sphere1${index}/SPhi         = 0. deg
d:Ge/Sphere1${index}/DPhi         = 360. deg
d:Ge/Sphere1${index}/STheta       = 0. deg
d:Ge/Sphere1${index}/DTheta       = 180. deg
d:Ge/Sphere1${index}/TransZ       = 2.1 mm
s:Ge/Sphere1${index}/DrawingStyle = "Solid"
s:Ge/Sphere1${index}/Color        = "green"
b:Ge/Sphere1${index}/IsParallel        = "True"
s:Ge/Sphere1${index}/ParallelWorldName = "ActiveSourceWorld"

s:Ge/Sphere1Polymer${index}/Type         = "TsSphere"
s:Ge/Sphere1Polymer${index}/Material     = "MatPolymer"
s:Ge/Sphere1Polymer${index}/Parent       = "Sphere1${index}"
d:Ge/Sphere1Polymer${index}/RMin         = 0. mm
d:Ge/Sphere1Polymer${index}/RMax         = 0.28 mm 
d:Ge/Sphere1Polymer${index}/SPhi         = 0. deg
d:Ge/Sphere1Polymer${index}/DPhi         = 360. deg
d:Ge/Sphere1Polymer${index}/STheta       = 0. deg
d:Ge/Sphere1Polymer${index}/DTheta       = 180. deg
s:Ge/Sphere1Polymer${index}/DrawingStyle = "Solid"
s:Ge/Sphere1Polymer${index}/Color        = "green"
b:Ge/Sphere1Polymer${index}/IsParallel        = "True"
s:Ge/Sphere1Polymer${index}/ParallelWorldName = "ActiveSourceWorld"

##### SPHERICAL POLYMER 2
s:Ge/Sphere2${index}/Type         = "TsSphere"
s:Ge/Sphere2${index}/Material     = "G4_Pd"
s:Ge/Sphere2${index}/Parent       = "ActiveSource${index}"
d:Ge/Sphere2${index}/RMin         = 0. mm
d:Ge/Sphere2${index}/RMax         = 0.2801 mm 
d:Ge/Sphere2${index}/SPhi         = 0. deg
d:Ge/Sphere2${index}/DPhi         = 360. deg
d:Ge/Sphere2${index}/STheta       = 0. deg
d:Ge/Sphere2${index}/DTheta       = 180. deg
d:Ge/Sphere2${index}/TransZ       = 1.5 mm
s:Ge/Sphere2${index}/DrawingStyle = "Solid"
s:Ge/Sphere2${index}/Color        = "green"
b:Ge/Sphere2${index}/IsParallel        = "True"
s:Ge/Sphere2${index}/ParallelWorldName = "ActiveSourceWorld"

s:Ge/Sphere2Polymer${index}/Type         = "TsSphere"
s:Ge/Sphere2Polymer${index}/Material     = "MatPolymer"
s:Ge/Sphere2Polymer${index}/Parent       = "Sphere2${index}"
d:Ge/Sphere2Polymer${index}/RMin         = 0. mm
d:Ge/Sphere2Polymer${index}/RMax         = 0.28 mm 
d:Ge/Sphere2Polymer${index}/SPhi         = 0. deg
d:Ge/Sphere2Polymer${index}/DPhi         = 360. deg
d:Ge/Sphere2Polymer${index}/STheta       = 0. deg
d:Ge/Sphere2Polymer${index}/DTheta       = 180. deg
s:Ge/Sphere2Polymer${index}/DrawingStyle = "Solid"
s:Ge/Sphere2Polymer${index}/Color        = "green"
b:Ge/Sphere2Polymer${index}/IsParallel        = "True"
s:Ge/Sphere2Polymer${index}/ParallelWorldName = "ActiveSourceWorld"

##### SPHERICAL POLYMER 3
s:Ge/Sphere3${index}/Type         = "TsSphere"
s:Ge/Sphere3${index}/Material     = "G4_Pd"
s:Ge/Sphere3${index}/Parent       = "ActiveSource${index}"
d:Ge/Sphere3${index}/RMin         = 0. mm
d:Ge/Sphere3${index}/RMax         = 0.2801 mm 
d:Ge/Sphere3${index}/SPhi         = 0. deg
d:Ge/Sphere3${index}/DPhi         = 360. deg
d:Ge/Sphere3${index}/STheta       = 0. deg
d:Ge/Sphere3${index}/DTheta       = 180. deg
d:Ge/Sphere3${index}/TransZ       = 0.9 mm
s:Ge/Sphere3${index}/DrawingStyle = "Solid"
s:Ge/Sphere3${index}/Color        = "green"
b:Ge/Sphere3${index}/IsParallel        = "True"
s:Ge/Sphere3${index}/ParallelWorldName = "ActiveSourceWorld"

s:Ge/Sphere3Polymer${index}/Type         = "TsSphere"
s:Ge/Sphere3Polymer${index}/Material     = "MatPolymer"
s:Ge/Sphere3Polymer${index}/Parent       = "Sphere3${index}"
d:Ge/Sphere3Polymer${index}/RMin         = 0. mm
d:Ge/Sphere3Polymer${index}/RMax         = 0.28 mm 
d:Ge/Sphere3Polymer${index}/SPhi         = 0. deg
d:Ge/Sphere3Polymer${index}/DPhi         = 360. deg
d:Ge/Sphere3Polymer${index}/STheta       = 0. deg
d:Ge/Sphere3Polymer${index}/DTheta       = 180. deg
s:Ge/Sphere3Polymer${index}/DrawingStyle = "Solid"
s:Ge/Sphere3Polymer${index}/Color        = "green"
b:Ge/Sphere3Polymer${index}/IsParallel        = "True"
s:Ge/Sphere3Polymer${index}/ParallelWorldName = "ActiveSourceWorld"

##### SPHERICAL POLYMER 4
s:Ge/Sphere4${index}/Type         = "TsSphere"
s:Ge/Sphere4${index}/Material     = "G4_Pd"
s:Ge/Sphere4${index}/Parent       = "ActiveSource${index}"
d:Ge/Sphere4${index}/RMin         = 0. mm
d:Ge/Sphere4${index}/RMax         = 0.2801 mm 
d:Ge/Sphere4${index}/SPhi         = 0. deg
d:Ge/Sphere4${index}/DPhi         = 360. deg
d:Ge/Sphere4${index}/STheta       = 0. deg
d:Ge/Sphere4${index}/DTheta       = 180. deg
d:Ge/Sphere4${index}/TransZ       = -0.9 mm
s:Ge/Sphere4${index}/DrawingStyle = "Solid"
s:Ge/Sphere4${index}/Color        = "green"
b:Ge/Sphere4${index}/IsParallel        = "True"
s:Ge/Sphere4${index}/ParallelWorldName = "ActiveSourceWorld"

s:Ge/Sphere4Polymer${index}/Type         = "TsSphere"
s:Ge/Sphere4Polymer${index}/Material     = "MatPolymer"
s:Ge/Sphere4Polymer${index}/Parent       = "Sphere4${index}"
d:Ge/Sphere4Polymer${index}/RMin         = 0. mm
d:Ge/Sphere4Polymer${index}/RMax         = 0.28 mm 
d:Ge/Sphere4Polymer${index}/SPhi         = 0. deg
d:Ge/Sphere4Polymer${index}/DPhi         = 360. deg
d:Ge/Sphere4Polymer${index}/STheta       = 0. deg
d:Ge/Sphere4Polymer${index}/DTheta       = 180. deg
s:Ge/Sphere4Polymer${index}/DrawingStyle = "Solid"
s:Ge/Sphere4Polymer${index}/Color        = "green"
b:Ge/Sphere4Polymer${index}/IsParallel        = "True"
s:Ge/Sphere4Polymer${index}/ParallelWorldName = "ActiveSourceWorld"

##### SPHERICAL POLYMER 5
s:Ge/Sphere5${index}/Type         = "TsSphere"
s:Ge/Sphere5${index}/Material     = "G4_Pd"
s:Ge/Sphere5${index}/Parent       = "ActiveSource${index}"
d:Ge/Sphere5${index}/RMin         = 0. mm
d:Ge/Sphere5${index}/RMax         = 0.2801 mm 
d:Ge/Sphere5${index}/SPhi         = 0. deg
d:Ge/Sphere5${index}/DPhi         = 360. deg
d:Ge/Sphere5${index}/STheta       = 0. deg
d:Ge/Sphere5${index}/DTheta       = 180. deg
d:Ge/Sphere5${index}/TransZ       = -1.5 mm
s:Ge/Sphere5${index}/DrawingStyle = "Solid"
s:Ge/Sphere5${index}/Color        = "green"
b:Ge/Sphere5${index}/IsParallel        = "True"
s:Ge/Sphere5${index}/ParallelWorldName = "ActiveSourceWorld"

s:Ge/Sphere5Polymer${index}/Type         = "TsSphere"
s:Ge/Sphere5Polymer${index}/Material     = "MatPolymer"
s:Ge/Sphere5Polymer${index}/Parent       = "Sphere5${index}"
d:Ge/Sphere5Polymer${index}/RMin         = 0. mm
d:Ge/Sphere5Polymer${index}/RMax         = 0.28 mm 
d:Ge/Sphere5Polymer${index}/SPhi         = 0. deg
d:Ge/Sphere5Polymer${index}/DPhi         = 360. deg
d:Ge/Sphere5Polymer${index}/STheta       = 0. deg
d:Ge/Sphere5Polymer${index}/DTheta       = 180. deg
s:Ge/Sphere5Polymer${index}/DrawingStyle = "Solid"
s:Ge/Sphere5Polymer${index}/Color        = "green"
b:Ge/Sphere5Polymer${index}/IsParallel        = "True"
s:Ge/Sphere5Polymer${index}/ParallelWorldName = "ActiveSourceWorld"

##### SPHERICAL POLYMER 6
s:Ge/Sphere6${index}/Type         = "TsSphere"
s:Ge/Sphere6${index}/Material     = "G4_Pd"
s:Ge/Sphere6${index}/Parent       = "ActiveSource${index}"
d:Ge/Sphere6${index}/RMin         = 0. mm
d:Ge/Sphere6${index}/RMax         = 0.2801 mm 
d:Ge/Sphere6${index}/SPhi         = 0. deg
d:Ge/Sphere6${index}/DPhi         = 360. deg
d:Ge/Sphere6${index}/STheta       = 0. deg
d:Ge/Sphere6${index}/DTheta       = 180. deg
d:Ge/Sphere6${index}/TransZ       = -2.1 mm
s:Ge/Sphere6${index}/DrawingStyle = "Solid"
s:Ge/Sphere6${index}/Color        = "green"
b:Ge/Sphere6${index}/IsParallel        = "True"
s:Ge/Sphere6${index}/ParallelWorldName = "ActiveSourceWorld"

s:Ge/Sphere6Polymer${index}/Type         = "TsSphere"
s:Ge/Sphere6Polymer${index}/Material     = "MatPolymer"
s:Ge/Sphere6Polymer${index}/Parent       = "Sphere6${index}"
d:Ge/Sphere6Polymer${index}/RMin         = 0. mm
d:Ge/Sphere6Polymer${index}/RMax         = 0.28 mm 
d:Ge/Sphere6Polymer${index}/SPhi         = 0. deg
d:Ge/Sphere6Polymer${index}/DPhi         = 360. deg
d:Ge/Sphere6Polymer${index}/STheta       = 0. deg
d:Ge/Sphere6Polymer${index}/DTheta       = 180. deg
s:Ge/Sphere6Polymer${index}/DrawingStyle = "Solid"
s:Ge/Sphere6Polymer${index}/Color        = "green"
b:Ge/Sphere6Polymer${index}/IsParallel        = "True"
s:Ge/Sphere6Polymer${index}/ParallelWorldName = "ActiveSourceWorld"
""")

SEED_EXTRA_PARAMETERS_NO_INDEX = """
sv:Ph/Default/LayeredMassGeometryWorlds =  2 "SeedsWorld" "ActiveSourceWorld"

iv:Gr/Color/transparent1 = 4 255 255 255 50
iv:Gr/Color/transparent2 = 4 255 255 255 120
"""

VOLUMETRIC_SOURCE_WITH_INDEX = Template("""
##### SOURCE #####
s:So/ActiveSource${index}/Type                       = "Volumetric"
s:So/ActiveSource${index}/Component                  = "ActiveSource${index}"
s:So/ActiveSource${index}/ActiveMaterial             = "G4_Pd"
s:So/ActiveSource${index}/BeamParticle               = "gamma"
i:So/ActiveSource${index}/MaxNumberOfPointsToSample  = 1000000000
s:So/ActiveSource${index}/BeamEnergySpectrumType     = "Discrete"
b:So/ActiveSource${index}/RecursivelyIncludeChildren = "T"
ic:So/ActiveSource${index}/NumberOfHistoriesInRun    = ${histories_per_seed}

#### Pd-103 SPECTRUM ####
dv:So/ActiveSource${index}/BeamEnergySpectrumValues = 15 2.7 20.074 20.216 22.699 22.724 23.172 39.748 53.29 62.41 241.88 294.98 317.72 357.45 443.79 497.08 keV
uv:So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled = 15 0.0873 0.224 0.425 0.0354 0.0685 0.0164 0.000683 0.0000003 0.0000104 0.000000005 0.000028 0.00000015 0.000221 0.00000015 0.0000396
uv:So/ActiveSource${index}/BeamEnergySpectrumWeights = 1.1660684279 * So/ActiveSource${index}/BeamEnergySpectrumWeightsUnscaled
""")


def volumetric_source(histories_per_seed,index):
    return VOLUMETRIC_SOURCE_WITH_INDEX.substitute(histories_per_seed=histories_per_seed, index=index)


def phsp_source(histories_per_seed,index):
    return "\nphsp for this source model needs to be implemented" + str(index)


def palladium103_best_2335_multiseed(number_of_seeds, positions_in_cm_x, positions_in_cm_y, positions_in_cm_z, histories_per_seed = '100', phsp = False):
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





