---
title: os_mon_mib(3) - Linux man page
source: "https://linux.die.net/man/3/os_mon_mib"
---

# os_mon_mib(3) - Linux man page

## Name

os_mon_mib - Loading and Unloading of OTP-OS-MON-MIB

## Description

Functions for loading and unloading the OTP-OS-MON-MIB into/from an SNMP agent. The instrumentation of the OTP-OS-MON-MIB uses Mnesia, hence Mnesia must be started prior to loading the OTP-OS-MON-MIB.

## Exports

load(Agent) -> ok | {error, Reason}

> Types:
> : 
>   Agent = pid() | atom()  
>   Reason = term()

> Loads the OTP-OS-MON-MIB.

unload(Agent) -> ok | {error, Reason}

> Types:
> : 
>   Agent = pid() | atom()  
>   Reason = term()

> Unloads the OTP-OS-MON-MIB.

## See Also

*****[os_mon](https://linux.die.net/man/6/os_mon)** (6)*** , *****[snmp](https://linux.die.net/man/3/snmp)** (3)***