---
title: save_joystick_data(3) - Linux man page
source: "https://linux.die.net/man/3/save_joystick_data"
---

# save_joystick_data(3) - Linux man page

## Name

save_joystick_data - Saves joystick calibration data. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int save_joystick_data(const char *filename);**

## Description

After all the headache of calibrating the joystick, you may not want to make your poor users repeat the process every time they run your program. Call this function to save the joystick calibration data into the specified configuration file, from which it can later be read by load_joystick_data(). Pass a NULL filename to write the data to the currently selected configuration file.

## Return Value

Returns zero on success, non-zero if the data could not be saved.

## See Also

***[load_joystick_data](https://linux.die.net/man/3/load_joystick_data)** (3)* , ***[set_config_file](https://linux.die.net/man/3/set_config_file)** (3)*

## Referenced By

**[push_config_state](https://linux.die.net/man/3/push_config_state)** (3)