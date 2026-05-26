---
title: dpns_seterrbuf(3) - Linux man page
source: "https://linux.die.net/man/3/dpns_seterrbuf"
---

# dpns_seterrbuf(3) - Linux man page

## Name

dpns_seterrbuf - set receiving buffer for error messages

## Synopsis

**int dpns_seterrbuf (char *** *buffer* **, int** *buflen* **)**

## Description

**dpns_seterrbuf** tells the name server client API the address and the size of the buffer to be used for error messages. If this routine is not called or if *buffer* is NULL, the messages are printed on **stderr** .

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOMEM**
: memory could not be allocated for the thread specific information.

## Author

**LCG Grid Deployment** Team

## Referenced By

**[dpm_python](https://linux.die.net/man/3/dpm_python)** (3)