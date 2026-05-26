---
title: coseventapp(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/coseventapp"
---

# coseventapp(3) - Linux man page

## Name

cosEventApp - The main module of the cosEvent application.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosEvent/include/*.hrl").*

This module contains the functions for starting and stopping the application.

## Exports

install() -> Return

> Types:
> : 
>   Return = ok | {'EXCEPTION', E} | {'EXIT', R}

> This operation installs the cosEvent application.

uninstall() -> Return

> Types:
> : 
>   Return = ok | {'EXCEPTION', E} | {'EXIT', R}

> This operation uninstalls the cosEvent application.

start() -> Return

> Types:
> : 
>   Return = ok | {error, Reason}

> This operation starts the cosEvent application.

stop() -> Return

> Types:
> : 
>   Return = ok | {error, Reason}

> This operation stops the cosEvent application.

start_channel() -> Channel

> Types:
> : 
>   Channel = #objref

> This operation creates a new instance of a **Event Channel** using the default settings.

start_channel(Options) -> Channel

> Types:
> : 
>   Options = [Option]  
>   Option = {pull_interval, Seconds} | {typecheck, Boolean} | {maxEvents, Integer} | {blocking, Boolean}  
>   Channel = #objref

> This operation creates a new instance of a **Event Channel**
> 
> > *
> > : *{pull_interval, Seconds}* - determine how often Proxy Pull Consumers will check for new events with the client application. The default value is 20 seconds.
> > 
> > *
> > : *{typecheck, Boolean}* - if this option is set to true the proxies will check if the supplied client object is of correct type. The default value is false.
> > 
> > *
> > : *{maxEvents, Integer}* - this option determine how many events the *ProxyPullSuppliers* will store before discarding events. If the limit is reached events will be discarded in any order. The default value is 300.
> > 
> > *
> > : *{blocking, Boolean}* - this option determine the behavior of the channel when handling events internally. If set to *true* the risk of a single event supplier floods the system is reduced, but the performance may also be reduced. The default value is *true* .

start_channel_link() -> Channel

> Types:
> : 
>   Channel = #objref

> This operation creates a new instance of a **Event Channel** , which is linked to the invoking process, using the default settings.

start_channel_link(Options) -> Channel

> Types:
> : 
>   Options = [Option]  
>   Option = {pull_interval, Seconds} | {typecheck, Boolean} | {maxEvents, Integer} | {blocking, Boolean}  
>   Channel = #objref

> This operation creates a new instance of a **Event Channel** , which is linked to the invoking process, with settings defined by the given options. Allowed options are the same as for *cosEventApp:start_channel/1* .

stop_channel(Channel) -> Reply

> Types:
> : 
>   Channel = #objref  
>   Reply = ok | {'EXCEPTION', E}

> This operation stop the target event channel.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEN6NIVflgP1idu5qGSFHC88&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTivfQerfurKAbSxVwgzn8Yh3lj_8c6bLKD33QRop7cyGsHKXAbC8NnWVUcLC7gLnWk2mBOCUwrpGmXfG91JgaAcho4WQ)