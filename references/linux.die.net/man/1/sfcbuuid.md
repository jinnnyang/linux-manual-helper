---
title: sfcbuuid(1) - Linux man page
source: "https://linux.die.net/man/1/sfcbuuid"
---

# sfcbuuid(1) - Linux man page

## Name

sfcbuuid - Script to create a universally unique identifier for the installed Small-Footprint CIM Broker (sfcb)

## Synopsis

**sfcbuuid** [ *options* ]

## Description

sfcbuuid can be used to create a universally unique identifier (uuid) for sfcb. The uuid will be stored in a file (usually /var/lib/sfcb/uuid). Whenever sfcb needs to return it's uuid to a requestor it will read the uuid file from this file.

## Options

**-u** *uuidfile*
: Full path name of the sfcb uuid file. Default is */var/lib/sfcb/uuid*

**-f**
: Remove an existing uuid file without asking for permission.

**-h**
: Display usage information and exit.

## Author

Viktor Mihajlovski <[MIHAJLOV@de.ibm.com](mailto:MIHAJLOV@de.ibm.com)>

## Bugs

The SBLIM project maintains a mailing list to which you should direct all questions regarding sfcb, sfcc, wbemcli, or any of the SBLIM providers. To subscribe to this mailing list visit

[http://lists.sourceforge.net/lists/listinfo/sblim-issues](http://lists.sourceforge.net/lists/listinfo/sblim-issues)

The SBLIM Project Bug tracking page can be found at

[http://sourceforge.net/tracker/?group_id=128809&atid=712784](http://sourceforge.net/tracker/?group_id=128809&atid=712784)

## Copyright

(C) Copyright IBM Corp. 2004, 2005

## Availability

The Small-Footprint CIM Broker (sfcb) is a part of the SBLIM project. The most recent version is available on the web at

[http://sblim.sourceforge.net/](http://sblim.sourceforge.net/)

## See Also

***[sfcbd](https://linux.die.net/man/1/sfcbd)** (1)* ,