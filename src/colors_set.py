def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return '#{:02x}{:02x}{:02x}'.format(*rgb)

def lighten_color(hex_color, factor=0.2):
    """
    factor: 0 → sin cambio
            1 → blanco total
    """
    r, g, b = hex_to_rgb(hex_color)
    
    new_r = int(r + (255 - r) * factor)
    new_g = int(g + (255 - g) * factor)
    new_b = int(b + (255 - b) * factor)
    
    return rgb_to_hex((new_r, new_g, new_b))

def generate_palette(hex_color, steps=5):
    """
    Genera tonos más claros del color base
    """
    return [lighten_color(hex_color, i/(steps+1)) for i in range(1, steps+1)]