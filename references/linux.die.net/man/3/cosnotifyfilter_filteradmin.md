---
title: cosnotifyfilter_filteradmin(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cosnotifyfilter_filteradmin"
---

# cosnotifyfilter_filteradmin(3) - Linux man page

## Name

CosNotifyFilter_FilterAdmin - This module implements the OMG CosNotifyFilter::FilterAdmin interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosNotification/include/*.hrl").*

All objects, which inherit this interface, export functions described in this module.

## Exports

add_filter(Object, Filter) -> FilterID

> Types:
> : 
>   Object = #objref  
>   Filter = #objref  
>   FilterID = long()

> This operation connects a new *Filter* to the target object. This *Filter* will, together with other associated *Filters* , be used to select events to forward. A unique Id is returned and should be used if we no longer want to consult the given *Filter* .

remove_filter(Object, FilterID) -> ok

> Types:
> : 
>   Object = #objref  
>   FilterID = long()

> If a certain *Filter* no longer should be associated with the target object this operation must be used. Events will no longer be tested against the *Filter* associated with the given Id.

get_filter(Object, FilterID) -> Reply

> Types:
> : 
>   Object = #objref  
>   FilterID = long()  
>   Reply = Filter | {'EXCEPTION', #'CosNotifyFilter_FilterNotFound'{}}  
>   Filter = #objref

> If the target object is associated with a *Filter* matching the given Id the reference will be returned. If no such *Filter* is known by the target object an exception is raised.

get_all_filters(Object) -> FilterIDSeq

> Types:
> : 
>   Object = #objref  
>   FilterIDSeq = [FilterID]  
>   FilterID = long()

> Id's for all *Filter* objects associated with the target object is returned by this operation.

remove_all_filters(Object) -> ok

> Types:
> : 
>   Object = #objref

> If we want to remove all *Filters* associated with the target object we can use this function.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDY1Hb8VJ8q9yJr81MhD28s&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT5kBLy9mL9K9GcPYYC73-tcK64k3DJ9pbcjDFaQviBsPQ2nH_fqdVNm6g2I346In5CF9G5sveqw8Q07131GVnXc_SHIA)