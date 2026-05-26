---
title: "arcsrmping(1): SRM ping client - Linux man page"
source: "https://linux.die.net/man/1/arcsrmping"
---

# arcsrmping(1) - Linux man page

## Name

arcsrmping - SRM ping client

## Description

The **arcsrmping** command is a ping client for the SRM service.

## Synopsis

**arcsrmping [options] service**

## Options

**-z** , **--conffile** = *filename*
: configuration file (default ~/.arc/client.conf)

**-t** , **--timeout** = *seconds*
: timeout in seconds (default 20)

**-d** , **--debug** = *debuglevel*
: FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG

**-v** , **--version**
: print version information

**-?** , **--help**
: print help

## Arguments

**service**
: A URL to an SRM service

## Extended Description

**arcsrmping** sends an SRM ping request to the SRM service and displays the result.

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

## Copyright

APACHE LICENSE Version 2.0

## Author

Mattias Ellert <[mattias.ellert@fysast.uu.se](mailto:mattias.ellert@fysast.uu.se)>