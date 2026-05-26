---
title: "pmnewcontext(3): establish new PMAPI context - Linux man page"
source: "https://linux.die.net/man/3/pmnewcontext"
---

# pmnewcontext(3) - Linux man page

## Name

**pmNewContext** - establish a new PMAPI context

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmNewContext(int** *type* **, const char *** *name* **);**

**cc ... -lpcp**

## Description

An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on some host, or an archive log of performance metrics as created by **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), or a standalone connection on the local host that does not involve **[pmcd](https://linux.die.net/man/1/pmcd)** (1).

**pmNewContext** may be used to establish a new context. The source of the metrics is identified by *name* , and may be either a host name ( *type* is **PM_CONTEXT_HOST** ), or the base name common to all of the physical files of an archive log ( *type* is **PM_CONTEXT_ARCHIVE** ).

For a *type* of **PM_CONTEXT_HOST** , in addition to identifying a host the *name* may also be used to encode additional optional information in the form of a **[pmcd](https://linux.die.net/man/1/pmcd)** (1) port number, a **[pmproxy](https://linux.die.net/man/1/pmproxy)** (1) hostname and a proxy port number. For example the *name* "app23:14321,4321@firewall.example.com:11111" specifies a connection on port *14321* (or port *4321* if *14321* is unavailable) to **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on the host *app23* via port *11111* to **[pmproxy](https://linux.die.net/man/1/pmproxy)** (1) on the host *firewall.example.com* .

For a *type* of **PM_CONTEXT_HOST** , *name* may also be the name of any of the physical files of an archive, e.g. *myarchive* **.meta** (the metadata file) or *myarchive* **.index** (the temporal index) or *myarchive* **.0** (the first data volume of the archive) or *myarchive* **.0.bz2** or *myarchive* **.0.bz** (the first data volume compressed with **[bzip2](https://linux.die.net/man/1/bzip2)** (1)) or *myarchive* **.0.gz** or *myarchive* **.0.Z** or *myarchive* **.0.z** (the first data volume compressed with **[gzip](https://linux.die.net/man/1/gzip)** (1)), *myarchive* **.1** or *myarchive* **.3.bz2** or *myarchive* **.42.gz** etc.

In the case where *type* is **PM_CONTEXT_LOCAL** , *name* is ignored, and the context uses a standalone connection to the PMDA methods used by **[pmcd](https://linux.die.net/man/1/pmcd)** (1). When this type of context is used, the range of accessible performance metrics is constrained to those from the operating system, and optionally the ''proc'', ''sample'' and ''ib'' PMDAs.

In the case where *type* is **PM_CONTEXT_HOST** , additional flags can be added to the *type* to indicate if the connection to **[pmcd](https://linux.die.net/man/1/pmcd)** (1) should be deferred ( **PM_CTXFLAG_SHALLOW** ) and if the file descriptor, used to communicate with **[pmcd](https://linux.die.net/man/1/pmcd)** (1), should not be shared across contexts ( **PM_CTXFLAG_EXCLUSIVE** ).

The initial instance profile is set up to select all instances in all instance domains. In the case of an archive, the initial collection time is also set to zero, so that an initial **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3) will result in the earliest set of metrics being returned from the archive.

Once established, the association between a context and a source of metrics is fixed for the life of the context, however routines are provided to independently manipulate both the instance profile (see **[pmaddprofile](https://linux.die.net/man/3/pmaddprofile)** (3) and **[pmdelprofile](https://linux.die.net/man/3/pmdelprofile)** (3)) and the collection time for archives (see **[pmsetmode](https://linux.die.net/man/3/pmsetmode)** (3)).

**pmNewContext** returns a handle that may be used with subsequent calls to **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3).

The new context remains the current PMAPI context for all subsequent calls across the PMAPI, until another call to **pmNewContext** (3) is made, or the context is explicitly changed with a call to **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3) or **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3), or destroyed using **[pmdestroycontext](https://linux.die.net/man/3/pmdestroycontext)** (3).

When attempting to connect to a remote **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on a machine that is booting, **pmNewContext** could potentially block for a long time until the remote machine finishes its initialization. **pmNewContext** will abort and return an error if the connection has not been established after some specified interval has elapsed. The default interval is 5 seconds. This may be modified by setting **PMCD_CONNECT_TIMEOUT** in the environment to a real number of seconds for the desired timeout. This is most useful in cases where the remote host is at the end of a slow network, requiring longer latencies to establish the connection correctly.

## Environment

**PMCD_CONNECT_TIMEOUT**

: Timeout period (in seconds) for **[pmcd](https://linux.die.net/man/1/pmcd)** (1) connection attempts.

**PMCD_PORT**
: TCP/IP **port** (s) for connecting to **[pmcd](https://linux.die.net/man/1/pmcd)** (1), historically was 4321 and more recently the officially registered port 44321; in the current release, **pmcd** listens on both these ports as a transitional arrangement. If used, should be set to a comma-separated list of numerical port numbers.

**PMDA_PATH**
: When searching for PMDAs to be loaded when *type* is **PM_CONTEXT_LOCAL** , the **PMDA_PATH** environment variable may be used to define a search path of directories to be used to locate the PMDA executables. The default search path is **$PCP_SHARE_DIR/lib:/usr/pcp/lib** .

## Caveats

When using a *type* of **PM_CONTEXT_LOCAL** , the operating system PMDA may export data structures directly from the kernel, which means that the **pmNewContext** caller should be an executable program compiled for the same object code format as the booted kernel.

In addition, applications using a **PM_CONTEXT_LOCAL** context must be single-threaded because the various DSO PMDAs may not be thread-safe. This restriction is enforced at the **PMAPI** (4), where routines may return the error code **PM_ERR_THREAD** if the library detects calls from more than one thread.

Applications that use **gethostbyname** (3N) should exercise caution because the static fields in *struct hostent* may not be preserved across some **PMAPI** (4) calls. In particular, **pmNewContext** (3) and **[pmreconnectcontext](https://linux.die.net/man/3/pmreconnectcontext)** (3) both may call **gethostbyname** (3N) internally.

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmproxy](https://linux.die.net/man/1/pmproxy)** (1), **[pmaddprofile](https://linux.die.net/man/3/pmaddprofile)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmdelprofile](https://linux.die.net/man/3/pmdelprofile)** (3), **[pmdestroycontext](https://linux.die.net/man/3/pmdestroycontext)** (3), **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmreconnectcontext](https://linux.die.net/man/3/pmreconnectcontext)** (3), **[pmsetmode](https://linux.die.net/man/3/pmsetmode)** (3), **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3), **[pmwhichcontext](https://linux.die.net/man/3/pmwhichcontext)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

**PM_ERR_PERMISSION**

: No permission to perform requested operation

**PM_ERR_CONNLIMIT**
: PMCD connection limit for this host exceeded

**PM_ERR_NOCONTEXT**
: Requested context type was not **PM_CONTEXT_LOCAL** , **PM_CONTEXT_HOST** or **PM_CONTEXT_ARCHIVE** .

## Referenced By

**[__pmlocalpmda](https://linux.die.net/man/3/__pmlocalpmda)** (3), **[__pmspeclocalpmda](https://linux.die.net/man/3/__pmspeclocalpmda)** (3), **[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), **[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmcontextconnectto](https://linux.die.net/man/3/pmcontextconnectto)** (3), **[pmcontextundef](https://linux.die.net/man/3/pmcontextundef)** (3), **[pmfetcharchive](https://linux.die.net/man/3/pmfetcharchive)** (3), **[pmgenmap](https://linux.die.net/man/1/pmgenmap)** (1), **[pmgetarchivelabel](https://linux.die.net/man/3/pmgetarchivelabel)** (3), **[pmgetcontextfd](https://linux.die.net/man/3/pmgetcontextfd)** (3), **[pmgetcontexthostname](https://linux.die.net/man/3/pmgetcontexthostname)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3), **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3), **[pmparsehostspec](https://linux.die.net/man/3/pmparsehostspec)** (3), **[pmregisterderived](https://linux.die.net/man/3/pmregisterderived)** (3), **[pmstat](https://linux.die.net/man/1/pmstat)** (1), **[pmtrimnamespace](https://linux.die.net/man/3/pmtrimnamespace)** (3)