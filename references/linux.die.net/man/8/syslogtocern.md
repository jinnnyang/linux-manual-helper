---
title: syslogtocern(8) - Linux man page
source: "https://linux.die.net/man/8/syslogtocern"
---

# syslogtocern(8) - Linux man page

## Name

syslogtocern - convert thttpd syslog entries into CERN Common Log format

## Synopsis

**syslogtocern** *logfile* ...

## Description

Reads one or more syslog files as input. Takes the thttpd entries, and converts them into CERN Combined Common Log format. Produces two files as output: access_log and error_log. If files with those names already exist in the current directory, they are overwritten.

## See Also

**[thttpd](https://linux.die.net/man/8/thttpd)** (8)

## BUGS / DEFICIENCIES

Lumps all thttpd processes together. It ought to produce separate files for each, identified by IP address and port number. However, that change represents a huge increase in complexity, so next version.

## Author

Copyright © 1995 by Jef Poskanzer <[jef@mail.acme.com](mailto:jef@mail.acme.com)>. All rights reserved.