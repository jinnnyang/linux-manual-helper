---
title: costimerevent_timereventservice(3) - Linux man page
source: "https://linux.die.net/man/3/costimerevent_timereventservice"
---

# costimerevent_timereventservice(3) - Linux man page

## Name

CosTimerEvent_TimerEventService - This module implements the OMG CosTimerEvent::TimerEventService interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosTime/include/*.hrl").*

## Exports

register(TimerEventService, CosEventCommPushConsumer, Data) -> TimerEventHandler

> Types:
> : 
>   TimerEventService = CosEventCommPushConsumer = TimerEventHandler = #objref  
>   Data = #any

> This operation will create a new *TimerEventHandler* object which will push given *Data* to given *CosEventCommPushConsumer* after the timer have been set.

unregister(TimerEventService, TimerEventHandler) -> ok

> Types:
> : 
>   TimerEventService = TimerEventHandler = #objref

> This operation will terminate the given TimerEventHandler.

event_time(TimerEventService, TimerEvent) -> UTO

> Types:
> : 
>   TimerEventService = #objref  
>   TimerEvent = #'CosTimerEvent_TimerEvent'{utc, event_data}  
>   utc =  
>   event_data = #any}  
>   UTO = #objref

> This operation returns a UTO containing the time at which the associated event was triggered.