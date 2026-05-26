---
title: "arcwsrf(1): run WSRF query against service - Linux man page"
source: "https://linux.die.net/man/1/arcwsrf"
---

# arcwsrf(1) - Linux man page

## Name

arcwsrf - run WSRF query against service

## Description

The **arcwsrf** command issues WSRF resource property query to service specified by its URL.

## Synopsis

**arcwsrf [options] service_url [query]**

## Options

-h, --help Show help options  
-p, --property=[-]name Request for specific Resource Property  
-t, --timeout=seconds timeout in seconds (default 20)  
-z, --conffile=filename configuration file (default ~/.arc/client.conf)  
-d, --debug=debuglevel FATAL, ERROR, WARNING, INFO, VERBOSE or DEBUG  
-v, --version print version information

**-p** , **--property**
: request specific Resource Property.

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

**service_url**
: URL of service to which request is sent

**query**
: query expression (usually XPath) to be sent

## Extended Description

The **arcwsrf** send WSRF query to specified service URL and prints response. If query is provided this query is sent to service. Otherwise request for whole information document or for selected properties (if -p options are specified) is made.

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

Aleksandr Konstantinov <[aleksandr.konstantinov@fys.uio.no](mailto:aleksandr.konstantinov@fys.uio.no)>

## See Also

***[arcinfo](https://linux.die.net/man/1/arcinfo)** (1)*