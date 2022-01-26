LDR_BRACHY_PHYSICS = """
# ====================================================== #
#                       PHYSICS                          #
# ====================================================== #
s:Ge/World/Material     = "G4_WATER"
sv:Ph/Default/Modules                  = 1 "g4em-livermore"
d:Ph/Default/CutForElectron            = 1 cm
b:Ph/Default/Auger                     = "F"
b:Ph/Default/AugerCascade              = "F"
b:Ph/Default/Fluorescence              = "T"
b:Ph/Default/DeexcitationIgnoreCut     = "T"
s:Ph/Default/Type = "Geant4_Modular"
sv:Ph/Default/LayeredMassGeometryWorlds = 1 "SeedsWorld"
"""