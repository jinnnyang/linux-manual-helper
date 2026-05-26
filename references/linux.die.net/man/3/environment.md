---
title: environment(3) - Linux man page
source: "https://linux.die.net/man/3/environment"
---

# environment(3) - Linux man page

## Name

Tcl_PutEnv - procedures to manipulate the environment

## Synopsis

```
#include <tcl.h>

 int
 Tcl_PutEnv ( string )
```

## Arguments

CONST char **string* (in)

Info about environment variable in the form NAME=value. The string is in native format.

_________________________________________________________________

## Description

**Tcl_PutEnv** sets an environment variable. The information is passed in a single string of the form NAME=value. This procedure is intended to be a stand-in for the UNIX **putenv** system call. All tcl-based applications using **putenv** should redefine it to **Tcl_PutEnv** so that they will interface properly to the Tcl runtime.

## Keywords

environment, variable