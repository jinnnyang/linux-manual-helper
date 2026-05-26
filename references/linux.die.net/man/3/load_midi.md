---
title: load_midi(3) - Linux man page
source: "https://linux.die.net/man/3/load_midi"
---

# load_midi(3) - Linux man page

## Name

load_midi - Loads a MIDI file. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**MIDI *load_midi(const char *filename);**

## Description

Loads a MIDI file (handles both format 0 and format 1). Example:

```
MIDI *music;
music = load_midi("backmus.mid");
if (!music)
   abort_on_error("Couldn't load background music!");
```

## Return Value

Returns a pointer to a MIDI structure, or NULL on error. Remember to free this MIDI file later to avoid memory leaks.

## See Also

***[destroy_midi](https://linux.die.net/man/3/destroy_midi)** (3)* , ***[play_midi](https://linux.die.net/man/3/play_midi)** (3)* , ***[get_midi_length](https://linux.die.net/man/3/get_midi_length)** (3)* , ***[exmidi](https://linux.die.net/man/3/exmidi)** (3)*

## Referenced By

**[lock_midi](https://linux.die.net/man/3/lock_midi)** (3), **[midi](https://linux.die.net/man/3/midi)** (3)