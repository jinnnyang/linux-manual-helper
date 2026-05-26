---
title: sfcbunstage(1) - Linux man page
source: "https://linux.die.net/man/1/sfcbunstage"
---

# sfcbunstage(1) - Linux man page

## Name

sfcbstage - Script to remove provider MOF and registration files from the Small-Footprint CIM Broker (sfcb) staging area

## Synopsis

**sfcbstage** [ *options* ] [ *mof...* ]

## Description

sfcbunstage removes provider mof and registration files from the sfcb staging area. Used to remove classes from sfcb offline. The class repository must be rebuilt with sfcbrepos and the sfcb CIMOM restarted before changes take effect.

## Options

**-n** *namespace*
: Namespace for which the class MOFs are to be deregistered. Default is *root/cimv2*

**-s** *stagingdir*
: Path to sfcb staging area containing class MOFs and registration files Default is */var/lib/sfcb/stage*

**-r** *registrationfile*
: Path to the provider registration file.

**-h**
: Display usage information and exit.

*mof*
: **Path** (s) to one of more class MOF files containing the CIM class definitions for the class(es) implemented by the provider

## Environment

**DESTDIR**
: If set, the value of this variable is prepended to the registration directory names. This can be useful to store the repository in a different location, i.e. when cross-compiling providers.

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

***[sfcbd](https://linux.die.net/man/1/sfcbd)** (1)* , ***[sfcbstage](https://linux.die.net/man/1/sfcbstage)** (1)* , ***[sfcbrepos](https://linux.die.net/man/1/sfcbrepos)** (1)*