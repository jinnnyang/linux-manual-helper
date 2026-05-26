---
title: cosnotifychanneladmin_proxypushconsumer(3) - Linux man page
source: "https://linux.die.net/man/3/cosnotifychanneladmin_proxypushconsumer"
---

# cosnotifychanneladmin_proxypushconsumer(3) - Linux man page

## Name

CosNotifyChannelAdmin_ProxyPushConsumer - This module implements the OMG CosNotifyChannelAdmin::ProxyPushConsumer interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosNotification/include/*.hrl").*

This module also exports the functions described in:

> *
> : **CosNotifyComm_NotifyPublish**
> 
> *
> : **CosNotification_QoSAdmin**
> 
> *
> : **CosNotifyFilter_FilterAdmin**
> 
> *
> : **CosNotifyChannelAdmin_ProxyConsumer**

## Exports

connect_any_push_supplier(ProxyPushConsumer, PushSupplier) -> Reply

> Types:
> : 
>   ProxyPushConsumer = #objref  
>   PushSupplier = #objref  
>   Reply = ok | {'EXCEPTION', #'CosEventChannelAdmin_AlreadyConnected'{}}

> This operation connects a *PushSupplier* to the target object. If a connection already exists the *AlreadyConnected* exception is raised.

push(ProxyPushConsumer, Event) -> Reply

> Types:
> : 
>   ProxyPushConsumer = #objref  
>   Event = #any  
>   Reply = ok | {'EXCEPTION', #'CosEventChannelAdmin_Disconnected'{}}

> This operation pushes an *#any{}* event to the target object. If no client have been connected the *Disconnected* exception is raised.

disconnect_push_consumer(ProxyPushConsumer) -> ok

> Types:
> : 
>   ProxyPushConsumer = #objref

> Invoking this operation will cause the target object to close the connection and terminate.