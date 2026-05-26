---
title: "arcget(1): ARC Get - Linux man page"
source: "https://linux.die.net/man/1/arcget"
---

# arcget(1) - Linux man page

## Name

arcget - ARC Get

## Description

The **arcget** command is used for retrieving the results from a job.

## Synopsis

**arcget [options] [job ...]**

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

**-D** , **--dir** = *dirname*
: download directory (the job directory will be created in this directory)

**-J** , **--usejobname**
: use the jobname instead of the short ID as the job directory name

**-k** , **--keep**
: keep files on the remote cluster (do not clean)

**-f** , **--force**
: force download (overwrite existing job directory)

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

The **arcget** command downloads the results after a job has completed on an grid enabled computing resource. Only the results of jobs that have finished can be downloaded. The job can be referred to either by the jobid that was returned by ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* at submission time or by its jobname if the job description that was submitted contained a jobname attribute.

More than one jobid and/or jobname can be given. If several jobs were submitted with the same jobname the results of all those jobs are downloaded. If the **--joblist** option is used the list of jobs is read from a file with the specified filename. By specifying the **--all** option, the results of all active jobs are downloaded.

The **--cluster** option can be used to select or reject jobs at specific clusters. See ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* for a discussion of the format of arguments to this option. The **--status** option can be used to select jobs in a specific state. These options can be repeated several times.

For each job that is downloaded a subdirectory will be created in the download directory that will contain the downloaded files.

If the download was successful the job will be removed from the remote cluster unless the **--keep** option was specified.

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

***[arccat](https://linux.die.net/man/1/arccat)** (1)* , ***[arcclean](https://linux.die.net/man/1/arcclean)** (1)* , ***[arccp](https://linux.die.net/man/1/arccp)** (1)* , ***[arcinfo](https://linux.die.net/man/1/arcinfo)** (1)* , ***[arckill](https://linux.die.net/man/1/arckill)** (1)* , ***[arcls](https://linux.die.net/man/1/arcls)** (1)* , ***[arcmigrate](https://linux.die.net/man/1/arcmigrate)** (1)* , ***[arcmkdir](https://linux.die.net/man/1/arcmkdir)** (1)* , ***[arcproxy](https://linux.die.net/man/1/arcproxy)** (1)* , ***[arcrenew](https://linux.die.net/man/1/arcrenew)** (1)* , ***[arcresub](https://linux.die.net/man/1/arcresub)** (1)* , ***[arcresume](https://linux.die.net/man/1/arcresume)** (1)* , ***[arcrm](https://linux.die.net/man/1/arcrm)** (1)* , ***[arcstat](https://linux.die.net/man/1/arcstat)** (1)* , ***[arcsub](https://linux.die.net/man/1/arcsub)** (1)* , ***[arcsync](https://linux.die.net/man/1/arcsync)** (1)* , ***[arctest](https://linux.die.net/man/1/arctest)** (1)*

## Referenced By

**[arcacl](https://linux.die.net/man/1/arcacl)** (1)