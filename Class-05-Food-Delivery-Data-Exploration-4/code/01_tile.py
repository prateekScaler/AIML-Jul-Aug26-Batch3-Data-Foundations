# Carried over from Class 4: np.tile makes real copies you can keep and edit.
import numpy as np

# New outlets: np.tile makes a real copy of the menu for each outlet, so one can be edited
menu = np.array([250, 40, 60])
outlets = np.tile(menu, (3, 1))
outlets[2, 0] = 260
print(outlets)
