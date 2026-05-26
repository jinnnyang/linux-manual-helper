---
title: cmdcmplt(3) - Linux man page
source: "https://linux.die.net/man/3/cmdcmplt"
---

# cmdcmplt(3) - Linux man page

## Name

Tcl_CommandComplete - Check for unmatched braces in a Tcl command

## Synopsis

```
#include <tcl.h>

 int
 Tcl_CommandComplete ( cmd )
```

## Arguments

CONST char **cmd* (in)

Command string to test for completeness.

_________________________________________________________________

## Description

**Tcl_CommandComplete** takes a Tcl command string as argument and determines whether it contains one or more complete commands (i.e. there are no unclosed quotes, braces, brackets, or variable references). If the command string is complete then it returns 1; otherwise it returns 0.

## Keywords

complete command, partial command

## Referenced By

**[objcmdwrite](https://linux.die.net/man/3/objcmdwrite)** (3), **[tclcommandwriting](https://linux.die.net/man/3/tclcommandwriting)** (3)