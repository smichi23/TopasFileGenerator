from string import Template

WORLD = Template("""
##### WORLD #####
d:Ge/World/HLX      = ${hlx}
d:Ge/World/HLY      = ${hly}
d:Ge/World/HLZ      = ${hlz}
s:Ge/World/Material = ${world_material}
""")


def world(hlx: str = '25 cm',
          hly: str = '25 cm',
          hlz: str = '25 cm',
          world_material: str = '"G4_WATER"') -> str:
    """
    Create the TOPAS parameters of the world. Users can use their own world size and material.

    :param hlx: half-length in the x direction
    :param hly: half-length in the y direction
    :param hlz: half-length in the z direction
    :param world_material: material of the world
    :return: string with TOPAS world parameters
    """
    world_params = WORLD.substitute(hlx=hlx,
                                    hly=hly,
                                    hlz=hlz,
                                    world_material=world_material)
    return world_params
