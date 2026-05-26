---
title: "otp_mib(3): Handles OTP-MIB - Linux man page"
source: "https://linux.die.net/man/3/otp_mib"
---

# otp_mib(3) - Linux man page

## Name

otp_mib - Handles the OTP-MIB

## Description

The SNMP application should be used to start an SNMP agent. Then the API functions below can be used to load/unload the OTP-MIB into/from the agent. The instrumentation of the OTP-MIB uses Mnesia, hence Mnesia must be started prior to loading the OTP-MIB.

## Exports

load(Agent) -> ok | {error, Reason}

> Types:
> : 
>   Agent = pid() | atom()  
>   Reason = term()

> Loads the OTP-MIB.

unload(Agent) -> ok | {error, Reason}

> Types:
> : 
>   Agent = pid() | atom()  
>   Reason = term()

> Unloads the OTP-MIB.

## See Also

***[snmp](https://linux.die.net/man/3/snmp)** (3)*