---
title: "dpm_releasespace(3): release space - Linux man page"
source: "https://linux.die.net/man/3/dpm_releasespace"
---

# dpm_releasespace(3) - Linux man page

## Name

dpm_releasespace - release space

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpm_api.h"**

**int dpm_releasespace (char *** *s_token* **, int** *force* **)**

## Description

**dpm_releasespace** releases space.

The input arguments are:

*s_token*
: specifies the token returned by a previous reservespace request.

*force*
: force file release. If force is false (default), the space will not be released if it has files that are still pinned in the space.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**EINVAL**
: *s_token* is invalid (too long) or unknown.

**SENOSHOST**
: Host unknown.

**SEINTERNAL**
: Database error.

**SECOMERR**
: Communication error.

## Referenced By

**[dpm-releasespace](https://linux.die.net/man/1/dpm-releasespace)** (1)