---
title: "pmsignal(1): send signal to one/more processes - Linux man page"
source: "https://linux.die.net/man/1/pmsignal"
---

# pmsignal(1) - Linux man page

## Name

**pmsignal** - send a signal to one or more processes

## Synopsis

**$PCP_BINADM_DIR/pmsignal** [ **-a** | **-l** ] [ **-n** ] [ **-s** *signal* ] [ *PID* ...| *name* ...]

## Description

**pmsignal** provides a cross-platform event signalling mechanism for use with tools from the Performance Co-Pilot toolkit. It can be used to send a named *signal* (only HUP, USR1, TERM, and KILL are accepted). to one or more processes. The processes are specified using PID or the binary name (with **-a** option).

If a *signal* is not specified, then the TERM signal will be sent.

On Linux and UNIX platforms, *pmsignal* is a simple wrapper around the **[kill](https://linux.die.net/man/1/kill)** (1) command. On Windows, the is no direct equivalent to this mechanism, and so an alternate mechanism has been implemented - this is only honoured by PCP tools, however, not all Windows utilities.

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## See Also

**[kill](https://linux.die.net/man/1/kill)** (1), **[killall](https://linux.die.net/man/1/killall)** (1), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Referenced By

**[pmcd](https://linux.die.net/man/1/pmcd)** (1)