---
title: "arcinfo(1): ARC Info - Linux man page"
source: "https://linux.die.net/man/1/arcinfo"
---

# arcinfo(1) - Linux man page

## Name

arcinfo - ARC Info

## Description

The **arcinfo** command is used for obtaining status and information of clusters on the grid.

## Synopsis

**arcinfo [options] [cluster ...]**

## Options

**-c** , **--cluster** = *name*
: select one or more computing elements: *name* can be an alias for a single CE, a group of CEs or a URL

**-g** , **--index** = *name*
: select one or more registries: *name* can be an alias for a single registry, a group of registries or a URL

**-R** , **--rejectdiscovery** = *URL*
: skip the service with the given URL during service discovery

**-S** , **--submissioninterface** = *InterfaceName*
: only get information about executon targets which supports this job submission interface (e.g. org.nordugrid.gridftpjob, org.ogf.emies, org.nordugrid.xbes)

**-l** , **--long**
: long format (more information)

**-P** , **--listplugins**
: list the available plugins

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

## Extended Description

The **arcinfo** command is used to get the status and information of clusters and queues available on the grid. You can specify the URLs of cluster with the **--cluster** option, or by just listing them as arguments. The **--index** flag can be used to specify an index server which should be queried for clusters. Both of these flags take a service endpoint as argument. See ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* for a discussion of this format.

Detailed information about queried computing services can be obtained by specifying the **--long** flag.

When specifying the **--index** flag, the information about the computing services registered at the index server will queried rather than the status of the index server it self. Currently no command exist to query a index server.

## Files

**~/.arc/client.conf**
: Some options can be given default values by specifying them in the ARC client configuration file. By using the **--conffile** option a different configuration file can be used than the default.

## Environment Variables

**X509_USER_PROXY**
: The location of the user's grid proxy file. Shouldn't be set unless the proxy is in a non-standard location. Note that this could also be set in the client configuration file, however the environment variable overrides the settings in configuration.

**ARC_LOCATION**
: The location where ARC is installed can be specified by this variable. If not specified the install location will be determined from the path to the command being executed, and if this fails a WARNING will be given stating the location which will be used.

**ARC_PLUGIN_PATH**
: The location of ARC plugins can be specified by this variable. Multiple locations can be specified by separating them by : (; in Windows). The default location is **$ARC_LOCATION** /lib/arc (\ in Windows).

## Copyright

APACHE LICENSE Version 2.0

## Author

Mattias Ellert <[mattias.ellert@fysast.uu.se](mailto:mattias.ellert@fysast.uu.se)>

## See Also

***[arccat](https://linux.die.net/man/1/arccat)** (1)* , ***[arcclean](https://linux.die.net/man/1/arcclean)** (1)* , ***[arccp](https://linux.die.net/man/1/arccp)** (1)* , ***[arcget](https://linux.die.net/man/1/arcget)** (1)* , ***[arckill](https://linux.die.net/man/1/arckill)** (1)* , ***[arcls](https://linux.die.net/man/1/arcls)** (1)* , ***[arcmigrate](https://linux.die.net/man/1/arcmigrate)** (1)* , ***[arcmkdir](https://linux.die.net/man/1/arcmkdir)** (1)* , ***[arcproxy](https://linux.die.net/man/1/arcproxy)** (1)* , ***[arcrenew](https://linux.die.net/man/1/arcrenew)** (1)* , ***[arcresub](https://linux.die.net/man/1/arcresub)** (1)* , ***[arcresume](https://linux.die.net/man/1/arcresume)** (1)* , ***[arcrm](https://linux.die.net/man/1/arcrm)** (1)* , ***[arcstat](https://linux.die.net/man/1/arcstat)** (1)* , ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* , ***[arcsync](https://linux.die.net/man/1/arcsync)** (1)* , ***[arctest](https://linux.die.net/man/1/arctest)** (1)*

## Referenced By

**[arcacl](https://linux.die.net/man/1/arcacl)** (1), **[arcwsrf](https://linux.die.net/man/1/arcwsrf)** (1)