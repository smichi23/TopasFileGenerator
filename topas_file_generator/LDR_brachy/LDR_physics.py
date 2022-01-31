from string import Template

LDR_BRACHY_PHYSICS = Template("""
# ====================================================== #
#                       PHYSICS                          #
# ====================================================== #
s:Ge/World/Material     = "G4_WATER"
sv:Ph/Default/Modules                  = 1 "g4em-livermore"
b:Ph/Default/Auger                     = "F"
b:Ph/Default/AugerCascade              = "F"
b:Ph/Default/Fluorescence              = "T"
b:Ph/Default/DeexcitationIgnoreCut     = "T"
d:Ph/Default/CutForAllParticles = ${smaller_voxel_size} mm
s:Ph/Default/Type = "Geant4_Modular"
sv:Ph/Default/LayeredMassGeometryWorlds = 1 "SeedsWorld"
""")