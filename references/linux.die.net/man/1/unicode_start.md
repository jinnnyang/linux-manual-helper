---
title: unicode_start(1) - Linux man page
source: "https://linux.die.net/man/1/unicode_start"
---

# unicode_start(1) - Linux man page

## Name

unicode_start - put keyboard and console in unicode mode

## Synopsis

**unicode_start** [ *font* [ *umap* ]]

## Description

The **unicode_start** command will put the keyboard and console into Unicode (UTF-8) mode.

For the keyboard this means that one can attach 16-bit U+xxxx values to keyboard keys using **[loadkeys](https://linux.die.net/man/1/loadkeys)** (1), and have these appear as UTF-8 input to user programs. Also, that one can type hexadecimal Alt-xxxx using the numeric keypad, and again produce UTF-8.

For the console this means that the kernel expects UTF-8 output from user programs, and displays the output accordingly.

The parameter *font* is a font that is loaded. It should have a built-in Unicode map, or, if it hasn't, such a map can be given explicitly as second parameter. When no font was specified, the current font is kept.

## Note

Unicode mode is a parameter with a value per virtual console. However, usually the font and keymap is common to all consoles.

## See Also

**[dumpkeys](https://linux.die.net/man/1/dumpkeys)** (1), **[kbd_mode](https://linux.die.net/man/1/kbd_mode)** (1), **[loadkeys](https://linux.die.net/man/1/loadkeys)** (1), **[unicode_stop](https://linux.die.net/man/1/unicode_stop)** (1), ****[utf-8](https://linux.die.net/man/7/utf-8)** (7), setfont** (8)

## Referenced By

**[setfont](https://linux.die.net/man/8/setfont)** (8), **[setsysfont](https://linux.die.net/man/8/setsysfont)** (8)