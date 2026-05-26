---
title: digi_recorder(3) - Linux man page
source: "https://linux.die.net/man/3/digi_recorder"
---

# digi_recorder(3) - Linux man page

## Name

digi_recorder - Hook notifying you when a new sample buffer becomes available. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern void (*digi_recorder)();**

## Description

If set, this function is called by the input driver whenever a new sample buffer becomes available, at which point you can use read_sound_input() to copy the data into a more permanent location. It runs in an interrupt context, so it must execute very quickly, the code and all memory that it touches must be locked, and you cannot call any operating system routines or access disk files. This currently works only under DOS.

## See Also

***[install_sound_input](https://linux.die.net/man/3/install_sound_input)** (3)* , ***[start_sound_input](https://linux.die.net/man/3/start_sound_input)** (3)*