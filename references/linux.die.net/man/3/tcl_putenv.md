---
title: "tcl_putenv(3): procedures to change environment - Linux man page"
source: "https://linux.die.net/man/3/tcl_putenv"
---

# tcl_putenv(3) - Linux man page

## Name

Tcl_PutEnv - procedures to manipulate the environment

## Synopsis

```
#include <tcl.h>

 int
 Tcl_PutEnv ( assignment )
```

## Arguments

const char **assignnment* (in)

Info about environment variable in the format NAME=value. The *assignment* argument is in the system encoding.

_________________________________________________________________

## Description

**Tcl_PutEnv** sets an environment variable. The information is passed in a single string of the form NAME=value. This procedure is intended to be a stand-in for the UNIX **putenv** system call. All Tcl-based applications using **putenv** should redefine it to **Tcl_PutEnv** so that they will interface properly to the Tcl runtime.

## Keywords

environment, variable