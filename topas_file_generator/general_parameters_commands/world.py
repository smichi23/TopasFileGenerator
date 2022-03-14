from string import Template

WORLD = Template("""
##### WORLD #####
d:Ge/World/HLX      = ${hlx}
d:Ge/World/HLY      = ${hly}
d:Ge/World/HLZ      = ${hlz}
s:Ge/World/Material = ${world_material}
""")


def world(hlx='25 cm',
          hly='25 cm',
          hlz='25 cm',
          world_material='"G4_WATER"'):
    return WORLD.substitute(hlx=hlx, hly=hly, hlz=hlz, world_material=world_material)

# print(world())

