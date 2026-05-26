---
title: globus-domainname(1) - Linux man page
source: "https://linux.die.net/man/1/globus-domainname"
---

# globus-domainname(1) - Linux man page

## Name

globus-domainname - Print the local system's DNS domain name

## Synopsis

**globus-domainname** [ **options** ]

## Description

The **globus-domainname** program prints the domain name of the host it is running on. It uses the same algorithm as the **globus-hostname** command. Setting the **GLOBUS_HOSTNAME** environment variable will override values returned from gethostname() and gethostbyname().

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