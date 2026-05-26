---
title: "arcclean(1): ARC Clean - Linux man page"
source: "https://linux.die.net/man/1/arcclean"
---

# arcclean(1) - Linux man page

## Name

arcclean - ARC Clean

## Description

The **arcclean** command removes a job from the remote cluster.

## Synopsis

**arcclean [options] [job ...]**

## Options

**-a** , **--all**
: all jobs

**-j** , **--joblist** = *filename*
: the file storing information about active jobs (default ~/.arc/jobs.xml)

**-i** , **--jobids-from-file** = *filename*
: a file containing a list of jobIDs

**-c** , **--cluster** = *name*
: select one or more computing elements: *name* can be an alias for a single CE, a group of CEs or a URL

**-r** , **--rejectmanagement** = *URL*
: skip jobs which are on a computing element with a given URL

**-s** , **--status** = *statusstr*
: only select jobs whose status is statusstr

**-f** , **--force**
: removes the job from the local list of jobs even if the job is not found in the cluster's information system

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

## Arguments

**job** ...
: list of jobids and/or jobnames

## Extended Description

The **arcclean** command removes a job from the remote cluster. Only jobs that have finished can be removed. The job can be referred to either by the jobid that was returned by ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* at submission time or by its jobname if the job description that was submitted contained a jobname attribute.

More than one jobid and/or jobname can be given. If several jobs were submitted with the same jobname all those jobs are removed. If the **--joblist** option is used the list of jobs is read from a file with the specified filename. By specifying the **--all** option, all active jobs can be removed.

The **--cluster** option can be used to select or reject jobs at specific clusters. See ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* for a discussion of the format of arguments to this option. The **--status** option can be used to select jobs in a specific state. These options can be repeated several times.

The **--force** option removes the job from your local list of jobs even if the job can not be found in the remote information system. Jobs not appearing in the remote information system can also be removed from the local list by specifying the **--status** option with value **Undefined** .

## Files

**~/.arc/client.conf**
: Some options can be given default values by specifying them in the ARC client configuration file. By using the **--conffile** option a different configuration file can be used than the default.

**~/.arc/jobs.xml**
: This a local list of the user's active jobs. When a job is successfully submitted it is added to this list and when it is removed from the remote cluster it is removed from this list. This list is used as the list of all active jobs when the user specifies the **--all** option to the various NorduGrid ARC user interface commands. By using the **--joblist** option a different file can be used than the default.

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

## See Also

***[arccat](https://linux.die.net/man/1/arccat)** (1)* , ***[arccp](https://linux.die.net/man/1/arccp)** (1)* , ***[arcget](https://linux.die.net/man/1/arcget)** (1)* , ***[arcinfo](https://linux.die.net/man/1/arcinfo)** (1)* , ***[arckill](https://linux.die.net/man/1/arckill)** (1)* , ***[arcls](https://linux.die.net/man/1/arcls)** (1)* , ***[arcmigrate](https://linux.die.net/man/1/arcmigrate)** (1)* , ***[arcmkdir](https://linux.die.net/man/1/arcmkdir)** (1)* , ***[arcproxy](https://linux.die.net/man/1/arcproxy)** (1)* , ***[arcrenew](https://linux.die.net/man/1/arcrenew)** (1)* , ***[arcresub](https://linux.die.net/man/1/arcresub)** (1)* , ***[arcresume](https://linux.die.net/man/1/arcresume)** (1)* , ***[arcrm](https://linux.die.net/man/1/arcrm)** (1)* , ***[arcstat](https://linux.die.net/man/1/arcstat)** (1)* , ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* , ***[arcsync](https://linux.die.net/man/1/arcsync)** (1)* , ***[arctest](https://linux.die.net/man/1/arctest)** (1)*

## Referenced By

**[arcacl](https://linux.die.net/man/1/arcacl)** (1)