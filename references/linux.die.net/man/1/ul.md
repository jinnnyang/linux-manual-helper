---
title: "ul(1): do underlining - Linux man page"
source: "https://linux.die.net/man/1/ul"
---

# ul(1) - Linux man page

## Name

**ul** - do underlining

## Synopsis

**ul** [ **-i** ] [ **-t** *terminal* ] [ *name ...* ]

## Description

**Ul** reads the named files (or standard input if none are given) and translates occurrences of underscores to the sequence which indicates underlining for the terminal in use, as specified by the environment variable TERM. The *terminfo* database is read to determine the appropriate sequences for underlining. If the terminal is incapable of underlining, but is capable of a standout mode then that is used instead. If the terminal can overstrike, or handles underlining automatically, **ul** degenerates to **[cat](https://linux.die.net/man/1/cat)** (1). If the terminal cannot underline, underlining is ignored.

The following options are available:

```
-i '        Underlining is indicated by a separate line containingappropriate dashes '-'; this is useful when you want to look atthe underlining which is present in an nroff output stream on acrt-terminal.
```

: 
  **-t** *terminal*  
  Overrides the terminal type specified in the environment with *terminal* .
  
  ## Environment

The following environment variable is used:

```
TERM
```

The TERM variable is used to relate a tty device with its device capability description (see **[terminfo](https://linux.die.net/man/5/terminfo)** (5)). TERM is set at login time, either by the default terminal type specified in */etc/ttys* or as set during the login process by the user in their *login* file (see **setenv** (1)).

## See Also

**[man](https://linux.die.net/man/1/man)** (1), **[nroff](https://linux.die.net/man/1/nroff)** (1), **[colcrt](https://linux.die.net/man/1/colcrt)** (1)

## Bugs

Nroff usually outputs a series of backspaces and underlines intermixed with the text to indicate underlining. No attempt is made to optimize the backward motion.

## History

The **ul** command appeared in 3.0BSD.

## Availability

The ul command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

4th Berkeley Distribution June 6, 1993 4th Berkeley Distribution

## Referenced By

**[grotty](https://linux.die.net/man/1/grotty)** (1)