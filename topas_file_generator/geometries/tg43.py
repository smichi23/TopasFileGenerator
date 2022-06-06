from string import Template

TG43_PATIENT = Template("""
##### TG43 PATIENT #####
d:Ge/World/HLX       = ${hlx} mm # Half Length
d:Ge/World/HLY = ${hly} mm
d:Ge/World/HLZ = ${hlz} mm
s:Ge/World/Material = "G4_WATER"
""")