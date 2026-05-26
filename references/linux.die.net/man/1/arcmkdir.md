---
title: "arcmkdir(1): create directories - Linux man page"
source: "https://linux.die.net/man/1/arcmkdir"
---

# arcmkdir(1) - Linux man page

## Name

arcmkdir - create directories

## Description

The **arcmkdir** command creates directories on grid storage elements and indexing services.

## Synopsis

**arcmkdir [options] url**

## Options

**-p** , **--parents**
: make parent directories as needed

**-P** , **--listplugins**
: list the available plugins (protocols supported)

**-t** , **--timeout** = *seconds*
: timeout in seconds (default 20)

**-z** , **--conffile** = *filename*
: configuration file (default ~/.arc/client.conf)

**-d** , **--debug** = *debuglevel*
: FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG

**-v** , **--version**
: print version information

**-?** , **--help**
: print help

## Arguments

**url**
: the directory to create

## Extended Description

The **arcmkdir** command creates directories on grid storage elements and indexing services. If the parent directory does not exist and **-p** is not specified, then arcmkdir will probably fail, but it depends on the protocol. The permissions on the new directory are the default of the server, or if the protocol requires them to be specified then the directory is only readable/writable/searchable by the user (the equivalent of 700 on a file system).

If **url** starts from '@', the remaining argument is assumed to be a path to a local file containing a list of URLs, one per line. In this case **arcmkdir** performs like it were called multiple times - once for every URL.

Depending on the installed libraries (check with **-P** ), the following protocols may be used: file (file:// prefix may be omitted), *http, https, httpg,* ftp, gsiftp, lfc, rls, srm.

## Files

**~/.arc/client.conf**
: Some options can be given default values by specifying them in the ARC client configuration file. By using the **--conffile** option a different configuration file can be used than the default.

## Environment Variables

**X509_USER_PROXY**
: The location of the user's grid proxy file. Shouldn't be set unless the proxy is in a non-standard location.

**ARC_LOCATION**
: The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.

**ARC_PLUGIN_PATH**
: The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is **$ARC_LOCATION** /lib/arc (\ in Windows).

## Example

arcmkdir

lfc://lfc.org/grid/newdir

## Copyright

APACHE LICENSE Version 2.0

## Author

David Cameron <[david.cameron@cern.ch](mailto:david.cameron@cern.ch)>

## See Also

***[arccat](https://linux.die.net/man/1/arccat)** (1)* , ***[arcclean](https://linux.die.net/man/1/arcclean)** (1)* , ***[arccp](https://linux.die.net/man/1/arccp)** (1)* , ***[arcget](https://linux.die.net/man/1/arcget)** (1)* , ***[arcinfo](https://linux.die.net/man/1/arcinfo)** (1)* , ***[arckill](https://linux.die.net/man/1/arckill)** (1)* , ***[arcls](https://linux.die.net/man/1/arcls)** (1)* , ***[arcmigrate](https://linux.die.net/man/1/arcmigrate)** (1)* , ***[arcproxy](https://linux.die.net/man/1/arcproxy)** (1)* , ***[arcrenew](https://linux.die.net/man/1/arcrenew)** (1)* , ***[arcresub](https://linux.die.net/man/1/arcresub)** (1)* , ***[arcresume](https://linux.die.net/man/1/arcresume)** (1)* , ***[arcrm](https://linux.die.net/man/1/arcrm)** (1)* , ***[arcstat](https://linux.die.net/man/1/arcstat)** (1)* , ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* , ***[arcsync](https://linux.die.net/man/1/arcsync)** (1)* , ***[arctest](https://linux.die.net/man/1/arctest)** (1)*

## Referenced By

**[arcacl](https://linux.die.net/man/1/arcacl)** (1)