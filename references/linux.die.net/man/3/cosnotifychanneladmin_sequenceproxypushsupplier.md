---
title: cosnotifychanneladmin_sequenceproxypushsupplier(3) - Linux man page
source: "https://linux.die.net/man/3/cosnotifychanneladmin_sequenceproxypushsupplier"
---

# cosnotifychanneladmin_sequenceproxypushsupplier(3) - Linux man page

## Name

CosNotifyChannelAdmin_SequenceProxyPushSupplier - This module implements the OMG CosNotifyChannelAdmin::SequenceProxyPushSupplier interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosNotification/include/*.hrl").*

This module also exports the functions described in:

> *
> : **CosNotifyComm_NotifySubscribe**
> 
> *
> : **CosNotification_QoSAdmin**
> 
> *
> : **CosNotifyFilter_FilterAdmin**
> 
> *
> : **CosNotifyChannelAdmin_ProxySupplier**

## Exports

connect_sequence_push_consumer(SequenceProxyPushSupplier, PushConsumer) -> Reply

> Types:
> : 
>   SequenceProxyPushSupplier = #objref  
>   PushConsumer = #objref  
>   Reply = ok | {'EXCEPTION', #'CosEventChannelAdmin_AlreadyConnected'{}} | {'EXCEPTION', #'CosEventChannelAdmin_TypeError'{}}

> This operation connects a *PushConsumer* to the target object. If a connection already exists or the function *psuh_structured_events* is not supported the exceptions *AlreadyConnected* or *TypeError* will be raised respectively.

suspend_connection(SequenceProxyPushSupplier) -> Reply

> Types:
> : 
>   SequenceProxyPushSupplier = #objref  
>   Reply = ok | {'EXCEPTION', #'CosNotifyChannelAdmin_ConnectionAlreadyInactive'{}} | {'EXCEPTION', #'CosNotifyChannelAdmin_NotConnected'{}}

> This operation suspends the connection between the client and the target object. If no connection exists or the connection is already suspended an exception is raised.

resume_connection(SequenceProxyPushSupplier) -> Reply

> Types:
> : 
>   SequenceProxyPullConsumer = #objref  
>   Reply = ok | {'EXCEPTION', #'CosNotifyChannelAdmin_ConnectionAlreadyInactive'{}} | {'EXCEPTION', #'CosNotifyChannelAdmin_NotConnected'{}}

> If the connection have previously been suspended this operation must used if we want to resume the connection. If no object have been connected or the connection already is active an exception is raised.

disconnect_sequence_push_supplier(SequenceProxyPushSupplier) -> ok

> Types:
> : 
>   SequenceProxyPushSupplier = #objref

> This operation cause the target object to close the connection and terminate.