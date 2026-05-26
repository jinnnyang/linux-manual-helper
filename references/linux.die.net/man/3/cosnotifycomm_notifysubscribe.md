---
title: cosnotifycomm_notifysubscribe(3) - Linux man page
source: "https://linux.die.net/man/3/cosnotifycomm_notifysubscribe"
---

# cosnotifycomm_notifysubscribe(3) - Linux man page

## Name

CosNotifyComm_NotifySubscribe - This module implements the OMG CosNotifyComm::NotifySubscribe interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosNotification/include/*.hrl").*

All objects, which inherit this interface, export functions described in this module.

## Exports

subscription_change(Object, Added, Removed) -> Reply

> Types:
> : 
>   Object = #objref  
>   Added = Removed = EventTypeSeq  
>   EventTypeSeq = [type]  
>   Reply = ok | {'EXCEPTION', CosNotifyComm_InvalidEventType{type}}  
>   type = #'CosNotification_EventType'{domain_name, type_name}  
>   domain_name = type_name = string()

> This operation takes as input two sequences of event type names specifying events the client will and will not accept in the future respectively.