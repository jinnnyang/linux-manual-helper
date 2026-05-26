---
title: coseventchanneladmin_consumeradmin(3) - Linux man page
source: "https://linux.die.net/man/3/coseventchanneladmin_consumeradmin"
---

# coseventchanneladmin_consumeradmin(3) - Linux man page

## Name

CosEventChannelAdmin_ConsumerAdmin - This module implements a ConsumerAdmin interface, which allows consumers to be connected to the event channel.

## Description

The ConsumerAdmin interface defines the first step for connecting consumers to the event channel. It acts as a factory for creating proxy suppliers. Both consumer administration and supplier administration are defined as separate objects so that the creator of the channel can control the addition of suppliers and consumers.

To get access to all definitions include necessary *hrl* files by using:  
*-include_lib("cosEvent/include/*.hrl").*

## Exports

obtain_push_supplier(Object) -> Return

> Types:
> : 
>   Object = #objref  
>   Return = #objref

> This operation returns a ProxyPushSupplier object reference.

obtain_pull_supplier(Object) -> Return

> Types:
> : 
>   Object = #objref  
>   Return = #objref

> This operation returns a ProxyPullSupplier object reference.