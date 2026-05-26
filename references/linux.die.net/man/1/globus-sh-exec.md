---
title: globus-sh-exec(1) - Linux man page
source: "https://linux.die.net/man/1/globus-sh-exec"
---

# globus-sh-exec(1) - Linux man page

## Name

globus-sh-exec - Defines a set of GLOBUS_SH_ variables.

## Synopsis

**globus-sh-exec** [ **options** ]

## Description

Defines a set of GLOBUS_SH_ variables, then sources a user script. The user script is a local file, or can be referred to with a GASS URL.

Additional arguments "args ..." are passed on to the user script.

**-help**

: Shows help and exists

**-usage**
: Shows help and exists

**-version**
: Shows version and exits

**-list** , **-l**
: Lists the defined GLOBUS_ variables and exits

**-exec** , **-e**
: Commands are read from the argument line

## Exit Status

**0**

: Successful program execution.

## Author

The Globus Alliance, [http://www.globus.org/](http://www.globus.org/)

: Author.

## Copyright

Copyright © 1999-2012 University of Chicago