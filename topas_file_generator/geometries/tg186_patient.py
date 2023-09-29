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

TG186_PATIENT = Template("""
##### DICOM PATIENT #####
s:Ge/PatientGroup/Type   = "Group"
s:Ge/PatientGroup/Parent = "World"
d:Ge/World/HLX       = ${hlx} mm # Half Length
d:Ge/World/HLY = ${hly} mm
d:Ge/World/HLZ = ${hlz} mm
d:Ge/World/TransX = ${transx} mm
d:Ge/World/TransY = ${transy} mm
d:Ge/World/TransZ = ${transz} mm
d:Ge/World/RotX = ${rotx} deg
d:Ge/World/RotY = ${roty} deg
d:Ge/World/RotZ = ${rotz} deg


s:Ge/Patient/DataType  = "int"
s:Ge/Patient/InputDirectory = "${input_directory}/"
s:Ge/Patient/InputFile = "${input_file_name}"
s:Ge/Patient/Type  = "TsImageCube"
s:Ge/Patient/Parent = "PatientGroup"
s:Ge/Patient/Material = "G4_WATER"
d:Ge/Patient/RotX               = ${rotx} deg
d:Ge/Patient/RotY               = ${roty} deg
d:Ge/Patient/RotZ               = ${rotz} deg
i:Ge/Patient/NumberOfVoxelsX  =  ${nb_of_columns}
i:Ge/Patient/NumberOfVoxelsY  =  ${nb_of_rows}
iv:Ge/Patient/NumberOfVoxelsZ = 1 ${nb_of_slices}
d:Ge/Patient/VoxelSizeX       = ${voxel_size_x} mm
d:Ge/Patient/VoxelSizeY       = ${voxel_size_y} mm
dv:Ge/Patient/VoxelSizeZ       = 1 ${voxel_size_z} mm

#### TG186 Material Assignment
s:Ge/Patient/ImagingToMaterialConverter = "MaterialTagNumber"
iv:Ge/Patient/MaterialTagNumbers = ${tag_numbers}
sv:Ge/Patient/MaterialNames = ${material_names}
####
""")

TG186_PATIENT_v2 = Template("""
##### DICOM PATIENT #####
s:Ge/PatientGroup/Type      = "Group"
s:Ge/PatientGroup/Parent    = "World"
s:Ge/Patient/DataType       = "int"
s:Ge/Patient/InputDirectory = "${input_directory}/"
s:Ge/Patient/InputFile      = "${input_file_name}"
s:Ge/Patient/Type           = "TsImageCube"
s:Ge/Patient/Parent         = "PatientGroup"
s:Ge/Patient/Material       = "G4_WATER"
d:Ge/Patient/TransX         = ${transx} mm
d:Ge/Patient/TransY         = ${transy} mm
d:Ge/Patient/TransZ         = ${transz} mm
d:Ge/Patient/RotX           = ${rotx} deg
d:Ge/Patient/RotY           = ${roty} deg
d:Ge/Patient/RotZ           = ${rotz} deg

i:Ge/Patient/NumberOfVoxelsX  =  ${nb_of_columns}
i:Ge/Patient/NumberOfVoxelsY  =  ${nb_of_rows}
iv:Ge/Patient/NumberOfVoxelsZ = 1 ${nb_of_slices}
d:Ge/Patient/VoxelSizeX       = ${voxel_size_x} mm
d:Ge/Patient/VoxelSizeY       = ${voxel_size_y} mm
dv:Ge/Patient/VoxelSizeZ      = 1 ${voxel_size_z} mm

#### TG186 Material Assignment
s:Ge/Patient/ImagingToMaterialConverter = "MaterialTagNumber"
iv:Ge/Patient/MaterialTagNumbers = ${tag_numbers}
sv:Ge/Patient/MaterialNames = ${material_names}
####
""")



DICOM_PATIENT = Template("""
##### DICOM PATIENT ##### 
s:Ge/PatientGroup/Type   = "Group"
s:Ge/PatientGroup/Parent = "World"

s:Ge/Patient/Parent = "PatientGroup"
s:Ge/Patient/Material = "G4_WATER"
d:Ge/Patient/TransX   = 0. mm
d:Ge/Patient/TransY   = 0. mm
d:Ge/Patient/TransZ   = 0. mm
d:Ge/Patient/RotX     = 0. deg #180. deg
d:Ge/Patient/RotY     = 0. deg
d:Ge/Patient/RotZ     = 0. deg

s:Ge/Patient/Type                = "TsDicomPatient"
s:Ge/Patient/DicomDirectory      = "/Users/fberumen/Documents/topas_workdir/FilesForJPerl/LDR_implant/CTstructure"
sv:Ge/Patient/DicomModalityTags  = 1 "CT"
b:Ge/Patient/IgnoreInconsistentFrameOfReferenceUID = "F"

#### TG186 Material Assignment
s:Ge/Patient/ImagingToMaterialConverter = "MaterialTagNumber"

sv:Ma/ICRU46AverageSoftTissueMale/Components = 9 "Hydrogen" "Carbon" "Nitrogen" "Oxygen" "Sodium" "Phosphorus" "Sulfur" "Chlorine" "Potassium"
uv:Ma/ICRU46AverageSoftTissueMale/Fractions  = 9 0.105 0.256 0.027 0.602 0.001 0.002 0.003 0.002 0.002
d:Ma/ICRU46AverageSoftTissueMale/Density     = 1.03 g/cm3

sv:Ma/ICRU46UrinaryBladderFilled/Components = 9 "Hydrogen" "Carbon" "Nitrogen" "Oxygen" "Sodium" "Phosphorus" "Sulfur" "Chlorine" "Potassium"
uv:Ma/ICRU46UrinaryBladderFilled/Fractions  = 9 0.108 0.035 0.015 0.830 0.003 0.001 0.001 0.005 0.002
d:Ma/ICRU46UrinaryBladderFilled/Density     = 1.03 g/cm3

sv:Ma/TG186Prostate/Components = 8 "Hydrogen" "Carbon" "Nitrogen" "Oxygen" "Sodium" "Phosphorus" "Sulfur" "Potassium"
uv:Ma/TG186Prostate/Fractions  = 8 0.105 0.089 0.025 0.774 0.002 0.001 0.002 0.002
d:Ma/TG186Prostate/Density     = 1.04 g/cm3

sv:Ma/TG186MeanMaleSoftTissue/Components = 9 "Hydrogen" "Carbon" "Nitrogen" "Oxygen" "Sodium" "Phosphorus" "Sulfur" "Chlorine" "Potassium"
uv:Ma/TG186MeanMaleSoftTissue/Fractions  = 9 0.105 0.256 0.027 0.602 0.001 0.002 0.003 0.002 0.002
d:Ma/TG186MeanMaleSoftTissue/Density     = 1.03 g/cm3

# 0: body
# 1: bladder
# 2: rectum
# 3: prostate
# 4: urethra

iv:Ge/Patient/MaterialTagNumbers = 5 0 1 2 3 4
sv:Ge/Patient/MaterialNames = 5 "ICRU46AverageSoftTissueMale" "ICRU46UrinaryBladderFilled" "Air"  "TG186Prostate" "TG186MeanMaleSoftTissue"

s:Ma/ICRU46AverageSoftTissueMale/DefaultColor = "blue"
s:Ma/ICRU46UrinaryBladderFilled/DefaultColor  = "yellow"
s:Ma/TG186MeanMaleSoftTissue/DefaultColor     = "white"
s:Ma/Air/DefaultColor                         = "green"
s:Ma/TG186Prostate/DefaultColor               = "red"

i:Gr/ShowOnlyOutlineIfVoxelCountExceeds = 1000000000
iv:Ge/Patient/ShowSpecificSlicesZ = 1 20
""")


def patient_params():
    return DICOM_PATIENT

