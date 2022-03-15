from string import Template

PHYSICS_ALL_PARAMETERS = Template("""
sv:Ph/Default/Modules           = ${modules}
d:Ph/Default/CutForAllParticles = ${cut_for_all_particles}     
d:Ph/Default/CutForGamma        = ${cut_for_gamma}
d:Ph/Default/CutForElectron     = ${cut_for_electron}
d:Ph/Default/CutForPositron     = ${cut_for_positron}
d:Ph/Default/CutForProton       = ${cut_for_proton}
d:Ph/Default/CutForAlpha        = ${cut_for_alpha}
d:Ph/Default/CutForDeuteron     = ${cut_for_deuteron}
d:Ph/Default/CutForTriton       = ${cut_for_triton}
d:Ph/Default/EMRangeMin         = ${em_range_min}
d:Ph/Default/EMRangeMax         = ${em_range_max}
i:Ph/Default/EMBins             = ${em_bins}
i:Ph/Default/EMBinsPerDecade    = ${em_bins_per_decade}
b:Ph/Default/Fluorescence       = ${fluorescence}
b:Ph/Default/Auger              = ${auger}
b:Ph/Default/AugerCascade       = ${auger_cascade}
b:Ph/Default/PIXE               = ${pixe} 
b:Ph/Default/DeexcitationIgnoreCut = ${deexcitation_ignore_cut}
""")

BRACHYTHERAPY_PHYSICS_GENERAL = Template("""
sv:Ph/Default/Modules           = ${modules}
d:Ph/Default/CutForAllParticles = ${cut_for_all_particles}     
d:Ph/Default/CutForGamma        = ${cut_for_gamma}
d:Ph/Default/CutForElectron     = ${cut_for_electron}
d:Ph/Default/CutForPositron     = ${cut_for_positron}
b:Ph/Default/Fluorescence       = ${fluorescence}
b:Ph/Default/Auger              = ${auger}
b:Ph/Default/AugerCascade       = ${auger_cascade}
b:Ph/Default/DeexcitationIgnoreCut = ${deexcitation_ignore_cut}
""")

BRACHYTHERAPY_PHYSICS_TLE = Template("""
sv:Ph/Default/Modules       = ${modules}
d:Ph/Default/CutForElectron = ${cut_for_electron}
b:Ph/Default/Fluorescence   = ${fluorescence}
b:Ph/Default/DeexcitationIgnoreCut = ${deexcitation_ignore_cut}
""")


def brachytherapy_physics_tle(modules = '1 "g4em-livermore"',
                              cut_for_electron = '10 cm',
                              fluorescence = '"True"',
                              deexcitation_ignore_cut = '"True"'):

    return BRACHYTHERAPY_PHYSICS_TLE.substitute(modules=modules, cut_for_electron=cut_for_electron, fluorescence=fluorescence, deexcitation_ignore_cut=deexcitation_ignore_cut)


# print(brachytherapy_physics_tle())