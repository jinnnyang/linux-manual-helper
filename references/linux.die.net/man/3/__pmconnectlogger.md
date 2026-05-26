---
title: __pmconnectlogger(3) - Linux man page
source: "https://linux.die.net/man/3/__pmconnectlogger"
---

# __pmconnectlogger(3) - Linux man page

## Name

**__pmConnectLogger** - connect to a performance metrics logger control port

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>**

**int __pmConnectLogger(const char *** *hostname* **, int** *pid* **);**

**cc ... -lpcp**

## Description

Each instance of the Performance Co-Pilot (PCP) archive logger program **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) supports a control port on which **[__pmcontrollog](https://linux.die.net/man/3/__pmcontrollog)** (3) requests are received, and responses sent. Optionally, the **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) instance may be designated the ''primary'' logger.

**__pmConnectLogger** may be used to establish a control port connection to the **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) instance identified by process id *pid* on the host *hostname* .

One special case is supported; for the reserved *pid* value of **PM_LOG_CONTROL_PORT** the requested connection is to the control port for the ''primary'' logger, whatever its process id might be.

On success, **__pmConnectLogger** returns a non-negative integer, that is a file descriptor that may be used in subsequent communication with the **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) instance, e.g. for **[__pmcontrollog](https://linux.die.net/man/3/__pmcontrollog)** (3).

As the control port to **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) is not mulitplexed, applications using **__pmConnectLogger** should use **[close](https://linux.die.net/man/2/close)** (2) to terminate the connection to **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) as soon as they have finished communicating.

If the application connects, and the **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) instance subsequently terminates, e.g. because the associated **[pmcd](https://linux.die.net/man/1/pmcd)** (1) instance is terminated, the application will have to explicitly re-establish connection to a re-started **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) instance by calling **__pmConnectLogger** again.

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmlc](https://linux.die.net/man/1/pmlc)** (1), **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3) and **[__pmcontrollog](https://linux.die.net/man/3/__pmcontrollog)** (3).

## Diagnostics

**PM_ERR_PERMISSION**

: no permission to connect to the specified **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) instance

**-ECONNREFUSED**
: the designated **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) instance does not exist

**-EEADDRINUSE**
: the requested control port is already in use