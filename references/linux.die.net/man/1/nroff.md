---
title: "nroff(1): emulate nroff command with groff - Linux man page"
source: "https://linux.die.net/man/1/nroff"
---

# nroff(1) - Linux man page

## Name

nroff - emulate nroff command with groff

## Synopsis

**nroff** [ **-h** ] [ **-i** ] [ **-m** *name* ] [ **-n** *num* ] [ **-o** *list* ] [ **-p** ] [ **-r** *cn* ] [ **-S** ] [ **-t** ] [ **-T** *name* ] [ **-U** ] [ **-v** ] [ *file* ... ]

## Description

The **nroff** script emulates the **nroff** command using groff. Only **ascii** , **ascii8** , **latin1** , **utf8** , **nippon** , and **cp1047** are valid arguments for the **-T** option. If an invalid or no **-T** option is given, **nroff** checks the current locale to select a default output device. It first tries the **locale** program, then the environment variables **LC_ALL** , **LC_CTYPE** , and **LANG** , and finally the **LESSCHARSET** environment variable.

The **-h** and **-c** options are equivalent to **grotty** 's options **-h** (using tabs in the output) and **-c** (using the old output scheme instead of SGR escape sequences). The **-C** , **-i** , **-n** , **-m** , **-o** , and **-r** options have the effect described in **[troff](https://linux.die.net/man/1/troff)** (1). In addition, **nroff** silently ignores the options **-e** , **-q** , and **-s** (which are not implemented in **troff** ). Options **-p** (pic), **-t** (tbl), **-S** (safer), and **-U** (unsafe) are passed to **groff** . **-v** shows the version number.

## Environment

**GROFF_BIN_PATH**

: A colon separated list of directories in which to search for the **groff** executable before searching in PATH. If unset, '/usr/bin' is used.

## Notes

This shell script is basically intended for use with **[man](https://linux.die.net/man/1/man)** (1), so warnings are suppressed. nroff-style character definitions (in the file tty-char.tmac) are also loaded to emulate unrepresentable glyphs.

## See Also

**[groff](https://linux.die.net/man/1/groff)** (1), **[troff](https://linux.die.net/man/1/troff)** (1), **[grotty](https://linux.die.net/man/1/grotty)** (1)

## Referenced By

**[col](https://linux.die.net/man/1/col)** (1), **[colcrt](https://linux.die.net/man/1/colcrt)** (1), **[perlform](https://linux.die.net/man/1/perlform)** (1), **[perlpod](https://linux.die.net/man/1/perlpod)** (1), **[perlpod](https://linux.die.net/man/3/perlpod)** (3), **[pod2man](https://linux.die.net/man/1/pod2man)** (1), **[talk](https://linux.die.net/man/1/talk)** (1), **[ul](https://linux.die.net/man/1/ul)** (1), **[write](https://linux.die.net/man/1/write)** (1)