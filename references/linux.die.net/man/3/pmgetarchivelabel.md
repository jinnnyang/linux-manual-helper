---
title: pmgetarchivelabel(3) - Linux man page
source: "https://linux.die.net/man/3/pmgetarchivelabel"
---

# pmgetarchivelabel(3) - Linux man page

## Name

**pmGetArchiveLabel** - fetch the label record from a performance metrics archive log

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmGetArchiveLabel(pmLogLabel *** *lp* **);**

**cc ... -lpcp**

## Description

Within the framework of the Performance Co-Pilot (PCP), archive logs of performance metrics values may be accumulated and saved using the program **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1).

The routine **pmGetArchiveLabel** may be used to fetch the label record from an archive log that has already been opened using **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), or **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3), and thereby associated with the current Performance Metrics Application Programming Interface (PMAPI) context.

The result returned via the pointer *lp* is a structure that must be pre-allocated by the caller and has the following format (defined in **pmapi.h** ).

```
/*
 * Label Record at the start of every log file
 */
typedef struct {
  int        ll_magic;    /* PM_LOG_MAGIC | log format version no. */
  pid_t      ll_pid;      /* PID of logger */
  struct timeval ll_start;/* start of this log */
  char       ll_hostname[PM_LOG_MAXHOSTLEN]; /* name of collection host */
  char       ll_tz[40];   /* $TZ at collection host */
} pmLogLabel;
```
For an application, the most useful information from the archive label is likely to be in the fields *ll_start* , *ll_hostname* or *ll_tz* .

Note that the size of the *ll_hostname* field is *PM_LOG_MAXHOSTLEN* (64 bytes) which is less than **MAXHOSTNAMELEN** (see **[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)) in *IRIX6.5* or later. These semantics are necessary to retain backwards compatibility with the PCP archive file format.

**pmGetArchiveLabel** returns zero for success.

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4). Values for these variables may be obtained programatically using the **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3) function.

## See Also

**[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

**PM_ERR_NOCONTEXT**

: the current PMAPI context is either invalid, or not associated with an archive log

## Referenced By

**[__pmparsetime](https://linux.die.net/man/3/__pmparsetime)** (3), **[pmgetarchiveend](https://linux.die.net/man/3/pmgetarchiveend)** (3), **[pmgetcontexthostname](https://linux.die.net/man/3/pmgetcontexthostname)** (3), **[pmparsetimewindow](https://linux.die.net/man/3/pmparsetimewindow)** (3)