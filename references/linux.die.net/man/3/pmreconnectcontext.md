---
title: pmreconnectcontext(3) - Linux man page
source: "https://linux.die.net/man/3/pmreconnectcontext"
---

# pmreconnectcontext(3) - Linux man page

## Name

**pmReconnectContext** - reconnect to a PMAPI context

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmReconnectContext(int** *handle* **);**

**cc ... -lpcp**

## Description

As a consequence of network, host or Performance Metrics Collector Daemon (PMCD) failures, an applications connection to a PMCD may be established and then subsequently lost.

The routine **pmReconnectContext** allows an application to request that the context identified by *handle* should be re-established, provided the associated PMCD is accessible.

To avoid flooding the system with reconnect requests, **pmReconnectContext** will only attempt a reconnection after a suitable delay from the previous unsuccessful attempt to reconnect this context. This imposed restriction on the reconnect re-try time interval uses an exponential back-off so that the initial delay is 5 seconds after the first unsuccessful attempt, then 10 seconds, then 20 seconds, then 40 seconds and then 80 seconds thereafter.

The environment variable **PMCD_RECONNECT_TIMEOUT** may be used to redefine the back-off intervals, see **[pmapi](https://linux.die.net/man/3/pmapi)** (3).

If the reconnection succeeds, **pmReconnectContext** returns *handle* .

If *handle* identifies a context associated with an archive source of metrics, **pmReconnectContext** does nothing and returns *handle* .

Calling **pmReconnectContext** with a handle identifying a currently connected context will cause the connection to be broken before any reconnection is attempted.

Note that even in the case of a successful reconnection, **pmReconnectContext** does not change the current Performance Metrics Application Programming Interface (PMAPI) context.

When attempting to connect to a remote **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on a machine that is booting, **pmReconnectContext** could potentially block for a long time until the remote machine finishes its initialization. **pmReconnectContext** will abort and return an error if the connection has not been established after some specified interval has elapsed. The default interval is 5 seconds. This may be modified by setting **PMCD_CONNECT_TIMEOUT** in the environment to a real number of seconds for the desired timeout. This is most useful in cases where the remote host is at the end of a slow network, requiring longer latencies to establish the connection correctly.

## Environment

**PMCD_CONNECT_TIMEOUT**

: Timeout period (in seconds) for **[pmcd](https://linux.die.net/man/1/pmcd)** (1) connection attempts.

**PMCD_RECONNECT_TIMEOUT**
: Redefines the back-off intervals - refer to **[pmapi](https://linux.die.net/man/3/pmapi)** (3).

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) and **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3).

## Diagnostics

**PM_ERR_NOCONTEXT**

: *handle* does not identify a valid PMAPI context

**-ETIMEDOUT**
: The re-try time has not elapsed, or the reconnection is attempted and fails.

## Caveat

Applications that use **[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3) should exercise caution because the static fields in *struct hostent* may not be preserved across some **PMAPI** (4) calls. In particular, **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) and **pmReconnectContext** (3) both may call **[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3) internally.

## Referenced By

**[pmregisterderived](https://linux.die.net/man/3/pmregisterderived)** (3)