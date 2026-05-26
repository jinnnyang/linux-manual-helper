---
title: get_sound_input_cap_rate(3) - Linux man page
source: "https://linux.die.net/man/3/get_sound_input_cap_rate"
---

# get_sound_input_cap_rate(3) - Linux man page

## Name

get_sound_input_cap_rate - Returns the maximum sample frequency for recording. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int get_sound_input_cap_rate(int bits, int stereo);**

## Description

Returns the maximum possible sample frequency for recording in the specified format, or zero if these settings are not supported. The bits parameter is the number of bits of the audio, and stereo is a boolean parameter. Pass zero for mono, non-zero for stereo input. Example:

```
int max_freq;
...
/* What frequency can we record 8 bits mono at? */
max_freq = get_sound_input_cap_rate(8, 0);
if (max_freq > 22000) {
   /* Ok, 22KHz and above is good enough. */
}
```

## See Also

***[start_sound_input](https://linux.die.net/man/3/start_sound_input)** (3)* , ***[get_sound_input_cap_parm](https://linux.die.net/man/3/get_sound_input_cap_parm)** (3)* , ***[get_sound_input_cap_bits](https://linux.die.net/man/3/get_sound_input_cap_bits)** (3)* , ***[get_sound_input_cap_stereo](https://linux.die.net/man/3/get_sound_input_cap_stereo)** (3)*