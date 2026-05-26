---
title: "kbd_mode(1): report/set keyboard mode - Linux man page"
source: "https://linux.die.net/man/1/kbd_mode"
---

# kbd_mode(1) - Linux man page

## Name

kbd_mode - report or set the keyboard mode

## Synopsis

**kbd_mode** [ *-a | -u | -k | -s* ]

## Description

Without argument, **kbd_mode** prints the current keyboard mode (RAW, MEDIUMRAW or XLATE). With argument, it sets the keyboard mode as indicated:

-s: scancode mode (RAW),

-k: keycode mode (MEDIUMRAW),

-a: ASCII mode (XLATE),

-u: UTF-8 mode (UNICODE).

Of course the "-a" is only traditional, and the code used can be any 8-bit character set. With "-u" a 16-bit character set is expected, and these chars are transmitted to the kernel as 1, 2, or 3 bytes (following the UTF-8 coding). In these latter two modes the key mapping defined by **[loadkeys](https://linux.die.net/man/1/loadkeys)** (1) is used.

Warning: changing the keyboard mode, other than between ASCII and Unicode, will probably make your keyboard unusable. This command is only meant for use (say via remote login) when some program left your keyboard in the wrong state. Note that in some obsolete versions of this program the "-u" option was a synonym for "-s".

## See Also

**[loadkeys](https://linux.die.net/man/1/loadkeys)** (1)

## Referenced By

**[console_ioctl](https://linux.die.net/man/4/console_ioctl)** (4), **[unicode_start](https://linux.die.net/man/1/unicode_start)** (1), **[unicode_stop](https://linux.die.net/man/1/unicode_stop)** (1), **[x](https://linux.die.net/man/7/x)** (7)