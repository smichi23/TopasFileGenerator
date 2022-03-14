from string import Template

VIEW= Template("""
##### Graphics #####
b:Gr/Enable           = ${enable}
b:Ts/PauseBeforeQuit  = ${pause_before_quit}
s:Gr/View/Type        = "OpenGL"
u:Gr/View/Zoom        = ${zoom}
d:Gr/View/Phi         = ${phi_angle}
d:Gr/View/Theta       = ${theta_angle}
b:Gr/View/IncludeAxes = ${include_axes}
d:Gr/View/AxesSize    = ${axes_size}
i:Gr/View/WindowSizeX = ${window_size_x}
i:Gr/View/WindowSizeY = ${window_size_y}
""")

def graphics(enable='"True"',
             pause_before_quit='"True"',
             zoom = '75.0',
             phi_angle = '20 deg',
             theta_angle = '90 deg',
             include_axes = '"True"',
             axes_size = '5 mm',
             window_size_x = '900',
             window_size_y = '900'):
    return VIEW.substitute(enable=enable, pause_before_quit=pause_before_quit,zoom=zoom,phi_angle=phi_angle,theta_angle=theta_angle,include_axes=include_axes,axes_size=axes_size,window_size_x=window_size_x,window_size_y=window_size_y)

#print(graphics())