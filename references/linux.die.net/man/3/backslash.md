---
title: "backslash(3): parse backslash sequence - Linux man page"
source: "https://linux.die.net/man/3/backslash"
---

# backslash(3) - Linux man page

## Name

Tcl_Backslash - parse a backslash sequence

## Synopsis

```
#include <tcl.h>

 char
 Tcl_Backslash ( src, countPtr )
```

## Arguments

char **src* (in)

Pointer to a string starting with a backslash.

int **countPtr* (out)

If *countPtr* isn't NULL, **countPtr* gets filled in with number of characters in the backslash sequence, including the backslash character.

_________________________________________________________________

## Description

The use of **Tcl_Backslash** is deprecated in favor of **Tcl_UtfBackslash** . │

This is a utility procedure provided for backwards compatibility with │ non-internationalized Tcl extensions. It parses a backslash sequence │ and returns the low byte of the Unicode character corresponding to the │ sequence. **Tcl_Backslash** modifies **countPtr* to contain the number of characters in the backslash sequence.

See the Tcl manual entry for information on the valid backslash sequences. All of the sequences described in the Tcl manual entry are supported by **Tcl_Backslash** .

## SEE ALSO │

**Tcl** (n), **[tcl_utfbackslash](https://linux.die.net/man/3/tcl_utfbackslash)** (3)

## Keywords

backslash, parse

## Referenced By

**[objcmdwrite](https://linux.die.net/man/3/objcmdwrite)** (3), **[tclcommandwriting](https://linux.die.net/man/3/tclcommandwriting)** (3)