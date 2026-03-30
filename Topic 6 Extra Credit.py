plancks_constant = 6.63 * (10**-34)
Transitions_that_emit_visible_light_count = 0

def Ephoton_2_eV(ePhoton):
    return ePhoton * (1.6 * (10**-19))

def eV_2_F(photon_energy):
    return photon_energy/plancks_constant

def find_color_based_on_frequency(frequency):
    global Transitions_that_emit_visible_light_count
    if 7.69 * (10**14) > frequency > 6.59 * (10**14):
        Transitions_that_emit_visible_light_count += 1
        Color = "Violet"
        return Color
    elif 6.59 * (10**14) > frequency > 6.10 * (10**14):
        Transitions_that_emit_visible_light_count += 1
        Color = "Blue"
        return Color
    elif 6.10 * (10**14) > frequency > 5.20 * (10**14):
        Transitions_that_emit_visible_light_count += 1
        Color = "Green"
        return Color
    elif 5.20 * (10**14) > frequency > 5.03 * (10**14):
        Transitions_that_emit_visible_light_count += 1
        Color = "Yellow"
        return Color
    elif 5.03 * (10**14) > frequency > 4.82 * (10**14):
        Transitions_that_emit_visible_light_count += 1
        Color = "Orange"
        return Color
    elif 4.82 * (10**14) > frequency > 3.84 * (10**14):
        Transitions_that_emit_visible_light_count += 1
        Color = "Red"
        return Color
    elif frequency > 7.69 * (10**14) or frequency < 3.84 * (10**14):
        Color = "outside of the visbile light spectrum"
        return Color
    
def is_frequency_in_visible_light_spectrum(frequency):
    return 3.84 * (10**14) < frequency < 7.69 * (10**14)

def iterate(name: str, levels: list, energy: list, print_non_visible_energy_transitions: bool = False, precision: int = 2):
    #levels and energy must be aligned by the index!!!
    for i in levels:
        before_level = energy[levels.index(i)]
        for b in levels[(levels.index(i)):]:
            if i != b:
                after_level = energy[levels.index(b)]
                energy_difference = before_level - after_level
                if print_non_visible_energy_transitions == True:
                    print(f'Going from {name} Energy Level {i} to {b} creates an energy difference of {energy_difference:.{precision}f} eV and the color of the light will be {find_color_based_on_frequency(eV_2_F(Ephoton_2_eV(energy_difference)))}')
                else:
                    if is_frequency_in_visible_light_spectrum(eV_2_F(Ephoton_2_eV(energy_difference))) == True:
                        print(f'Going from {name} Energy Level {i} to {b} creates an energy difference of {energy_difference:.{precision}f} eV and the color of the light will be {find_color_based_on_frequency(eV_2_F(Ephoton_2_eV(energy_difference)))}')
        if print_non_visible_energy_transitions == True:
            print('')

def custom_element(name: str, energy_level_expression: function, end_level: int, precision: int, print_all_energy_transitions: bool = True):
    # This function allows you to input the expression used to calculate energy levels, and generate an aligned levels and energy level list to use for the iterate function.
    end_level += 1
    custom_element_levels = []
    custom_element_energy = []
    for i in range(end_level):
        if i != 0:
            custom_element_levels.insert(0, i)
    for i in range(end_level):
        if i != 0:
            custom_element_energy.insert(0, energy_level_expression(i))
    
    iterate(name, custom_element_levels, custom_element_energy, print_all_energy_transitions, precision)

hydrogen_levels = [7, 6, 5, 4, 3, 2, 1]
hydrogen_energy = [0.0, -0.38, -0.54, -0.85, -1.51, -3.40, -13.60]

mercury_levels = ["J", "I", "H", "G", "F", "E", "D", "C", "B", "A"]
mercury_energy = [0.0, -1.56, -1.57, -2.48, -2.68, -3.71, -4.95, -5.52, -5.74, -10.38]

iterate("Hydrogen", hydrogen_levels, hydrogen_energy)
print("---------------------------------------------------------------------------------------------------------------------------")
iterate("Mercury", mercury_levels, mercury_energy)

'''
custom_element(name="Hydrogen", 
               energy_level_expression=lambda i: -13.6/(i**2), 
               end_level=10, 
               precision=4,
               print_all_energy_transitions = True
)
'''

print('')
print(f'The total number of energy transitions that would result in visible light being produced is {Transitions_that_emit_visible_light_count}')