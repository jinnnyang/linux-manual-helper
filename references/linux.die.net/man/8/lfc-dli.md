---
title: lfc-dli(8) - Linux man page
source: "https://linux.die.net/man/8/lfc-dli"
---

# lfc-dli(8) - Linux man page

## Name

lfc-dli - start the LFC Data Location Interface server

## Synopsis

**lfc-dli** [ **-l** *log_file* ]

## Description

The **lfc-dli** command starts the LFC Data Location Interface server. This command is usually executed at system startup time ( **/etc/rc.local** ). This will create a pool of threads, look for requests and pass them to the LFC. When a request has been completed, the thread becomes idle until it is allocated to another request.

All error messages and statistical information are kept in a log.

The Data Location Interface server listen port number can be defined on client hosts and on the server itself in either of the following ways:

> setting an environment variable DLI_PORT
> 
> > setenv DLI_PORT 8085
> 
> an entry in **/etc/shift.conf** like:
> 
> > DLI PORT 8085

If none of these methods is used, the default port number is taken from the definition of DLI_PORT in dli_server.h.

In the log each entry has a timestamp. For each user request there is one message giving information about the requestor (hostname) and one message DLI98 giving the request itself. The completion code of the request is also logged.

## Options

**-l** *log_file*
: Specifies a different path for the LFC Data Location Interface server log file. The special value **syslog** will send the log messages to the system logger syslogd.

## Files

**/var/log/dli/log**

## Examples

Here is a small log:
: 
  ```
  05/18 16:27:21  1942 dli: started
  05/18 22:10:33  1942,0 listReplicas: request from lxb2016.cern.ch
  05/18 22:10:33  1942,0 listReplicas: DLI98 - listReplicas lfn:/grid/dteam/foo888
  05/18 22:10:34  1942,0 listReplicas: returns 0
  05/18 22:12:10  1942,0 listReplicas: request from lxb2016.cern.ch
  05/18 22:12:10  1942,0 listReplicas: DLI98 - listReplicas guid:41b20a76-2287-4f81-9750-7e2eb4d199c8
  05/18 22:12:11  1942,0 listReplicas: returns 0
  ```

## See Also

*****[clogit](https://linux.die.net/man/3/clogit)** (3)*** , *****lfcdaemon** (1)***