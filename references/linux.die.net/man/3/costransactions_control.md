---
title: costransactions_control(3) - Linux man page
source: "https://linux.die.net/man/3/costransactions_control"
---

# costransactions_control(3) - Linux man page

## Name

CosTransactions_Control - This module implements the OMG CosTransactions::Control interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosTransactions/include/CosTransactions.hrl").*

## Exports

get_coordinator(Control) -> Return

> Types:
> : 
>   Control = #objref  
>   Return = Coordinator | {'EXCEPTION', E}  
>   Coordinator = #objref  
>   E = #'CosTransactions_Unavailable' {}

> This operation returns the Coordinator object associated with the target object. The Coordinator supports operations for termination of a transaction.

get_terminator(Control) -> Return

> Types:
> : 
>   Control = #objref  
>   Return = Terminator | {'EXCEPTION', E}  
>   Terminator = #objref  
>   E = #'CosTransactions_Unavailable' {}

> This operation returns the Terminator object associated with the target object. The Terminator supports operations for termination of a transaction.