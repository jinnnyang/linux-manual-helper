---
title: cosnotifycomm_notifypublish(3) - Linux man page
source: "https://linux.die.net/man/3/cosnotifycomm_notifypublish"
---

# cosnotifycomm_notifypublish(3) - Linux man page

## Name

CosNotifyComm_NotifyPublish - This module implements the OMG CosNotifyComm::NotifyPublish interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosNotification/include/*.hrl").*

All objects, which inherit this interface, export functions described in this module.

## Exports

offer_change(Object, Added, Removed) -> Reply

> Types:
> : 
>   Object = #objref  
>   Added = Removed = EventTypeSeq  
>   EventTypeSeq = [type]  
>   Reply = ok | {'EXCEPTION', CosNotifyComm_InvalidEventType{type}}  
>   type = #'CosNotification_EventType'{domain_name, type_name}  
>   domain_name = type_name = string()

> Objects supporting this interface can be informed by supplier objects about which type of events that will be delivered in the future. This operation accepts two parameters describing new and old event types respectively. If any of the supplied event type names is syntactically incorrect an exception is raised.