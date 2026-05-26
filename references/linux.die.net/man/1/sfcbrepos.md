---
title: sfcbrepos(1) - Linux man page
source: "https://linux.die.net/man/1/sfcbrepos"
---

# sfcbrepos(1) - Linux man page

## Name

sfcbrepos - Script to rebuild the Small-Footprint CIM Broker (sfcb) class repository

## Synopsis

**sfcbrepos** [ *options* ]

## Description

sfcbrepos rebuilds the sfcb class repository from the staging files. Rebuilding is done offline and the sfcb CIMOM must be restarted for changes to take effect.

## Options

Supported command line options are:

**-c** *schemadir*
: Path to obtain the CIM Schema classes. Default is */usr/share/mof/cim-current*

**-s** *stagingdir*
: Path to sfcb staging area containing class MOFs and registration files Default is */var/lib/sfcb/stage*

**-r** *registrationdir*
: Path to the sfcb registration directory, containing the root of the class repository directory tree. Default is */var/lib/sfcb/registration*

**-f**
: Force option. Without this option you will be prompted to confirm creating a new class repository (and delete the old one). Setting this option will rebuild the new sfcb repository without prompting.

**-i**
: Do *not* migrate instances from previous repository

**-b** *backendopts*
: Set special backend options for sfcbmof. Valid options are: **P32** - compile for PowerPC target; **Q** - skip qualifiers in output file; **q** - skip Description, ValueMap, and Values qualifiers in output file. Note: eliminating qualifiers will often significantly reduce the size of the class repository.

**-X** *platform*
: Alias of **-b**

**-h**
: Display usage information and exit.

## Files

*/usr/share/mof/cim-current/CIM_Schema.mof*
: CIM Schema

*/var/lib/sfcb/registration/providerRegister*
: Contains registration data for all installed providers.

*/var/lib/sfcb/registration/providerRegister.previous*
: Contains registration data for all installed providers from previous time sfcbrepos was run. This can be used to restore an earlier class repository in case sfcbrepos generates a corrupt one.

*/var/lib/sfcb/registration/repository*
: Contain class repository directory for all supported CIM namespaces.

*/var/lib/sfcb/registration/repository.previous*
: Contain class repository directory for all supported CIM namespaces from the previous time sfcbrepos was run. This can be used to restore an earlier class repository in case sfcbrepos generates a corrupt one.

*/var/lib/sfcb/registration/repository/.../classSchemas*
: Class data for a namespace.

*/var/lib/sfcb/stage/default.reg*
: Registration data for the default built-in sfcb internal providers.

*/var/lib/sfcb/stage/mofs/root/interop/interop.mof*
: Dummy classes used to added CIM indication support to the default interop namespace.

*/var/lib/sfcb/registration/stage/mofs/.../*.mof*
: Class definitions for all installed providers.

*/var/lib/sfcb/registration/stage/regs/*.reg*
: Registration info for all installed providers.

## Environment

**DESTDIR**
: If set, the value of this variable is prepended to the registration directory names. This can be useful to store the repository in a different location, i.e. when cross-compiling providers.

## Libraries

Requires libsfcBrokerCore.a

## Author

Adrian Schuur <[schuur@de.ibm.com](mailto:schuur@de.ibm.com)>

## Bugs

The SBLIM project maintains a mailing list to which you should direct all questions regarding sfcb, sfcc, wbemcli, or any of the SBLIM providers. To subscribe to this mailing list visit

[http://lists.sourceforge.net/lists/listinfo/sblim-issues](http://lists.sourceforge.net/lists/listinfo/sblim-issues)

The SBLIM Project Bug tracking page can be found at

[http://sourceforge.net/tracker/?group_id=128809&atid=712784](http://sourceforge.net/tracker/?group_id=128809&atid=712784)

## Copyright

(C) Copyright IBM Corp. 2004, 2005, 2009

## Availability

The Small-Footprint CIM Broker (sfcb) is a part of the SBLIM project. The most recent version is available on the web at

[http://sblim.sourceforge.net/](http://sblim.sourceforge.net/)

## See Also

*****[sfcbd](https://linux.die.net/man/1/sfcbd)** (1)*** **,** ***[sfcbstage](https://linux.die.net/man/1/sfcbstage)** (1)* , ***[sfcbunstage](https://linux.die.net/man/1/sfcbunstage)** (1)* , ***[getschema](https://linux.die.net/man/1/getschema)** (1)*