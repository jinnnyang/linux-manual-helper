---
title: unicode_stop(1) - Linux man page
source: "https://linux.die.net/man/1/unicode_stop"
---

# unicode_stop(1) - Linux man page

## Name

unicode_stop - revert keyboard and console from unicode mode

## Synopsis

**unicode_stop**

## Description

The **unicode_stop** command will more-or-less undo the effect of **unicode_start** . It puts the keyboard in ASCII (XLATE) mode, and clears the console UTF-8 mode.

## See Also

**[kbd_mode](https://linux.die.net/man/1/kbd_mode)** (1), **[unicode_start](https://linux.die.net/man/1/unicode_start)** (1), ****[utf-8](https://linux.die.net/man/7/utf-8)** (7), setfont** (8)