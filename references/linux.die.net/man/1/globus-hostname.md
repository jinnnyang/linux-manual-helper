---
title: globus-hostname(1) - Linux man page
source: "https://linux.die.net/man/1/globus-hostname"
---

# globus-hostname(1) - Linux man page

## Name

globus-hostname - globus-hostname returns the system host name

## Synopsis

**globus-hostname** [ **options** ]

## Description

**globus-hostname** attempts to determine a fully-qualified name for the host it is executing on. It performs the same name checks that the C globus_common library uses, including checking for the **GLOBUS_HOSTNAME** environment variable, and optionally performing a name server lookup of the local host name.

Options to **globus-hostname** are:

**-help**

: Show usage information and exit.

**-version**
: Show version information and exit.

## Exit Status

**0**

: Successful program execution.

## Author

The Globus Alliance, [http://www.globus.org/](http://www.globus.org/)

: Author.

## Copyright

Copyright © 1999-2012 University of Chicago