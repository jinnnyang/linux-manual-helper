---
title: cospropertyservice_propertiesiterator(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cospropertyservice_propertiesiterator"
---

# cospropertyservice_propertiesiterator(3) - Linux man page

## Name

CosPropertyService_PropertiesIterator - This module implements the OMG CosPropertyService::PropertiesIterator interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosProperty/include/CosPropertyService.hrl").*

## Exports

reset(Iterator) -> ok

> Types:
> : 
>   Iterator = #objref

> This operation resets the position to the first property.

next_one(Iterator) -> Reply

> Types:
> : 
>   Iterator = #objref  
>   Reply = {boolean(), #'CosPropertyService_Property'{property_name = Name, property_value = Value}}  
>   Name = string()  
>   Value = #any

> This operation returns true . If false is returned the out parameter is a non-valid Property.

next_n(Iterator, HowMany) -> Reply

> Types:
> : 
>   Iterator = #objref  
>   HowMany = long()  
>   Reply = {boolean(), Properties}  
>   Properties = [#'CosPropertyService_Property'{property_name = Name, property_value = Value}]  
>   Name = string()  
>   Value = #any

> This operation returns true if the requested number of properties can be delivered and there are additional properties. If false is returned and a sequence of max *HowMany* properties will be returned and no more properties can be delivered.

destroy(Iterator) -> ok

> Types:
> : 
>   Iterator = #objref

> This operation will terminate the Iterator and all subsequent calls will fail.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDY1Hb8VJ8q9yJr81MhD28s&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTz-C9hVhXhf8PC6eLdW2pHvKmUo5Rtrgd2sJkZDflQravxIVUKv6tdi8iiOCGyA113xKG3YVSzVDOnKOFO8PtJIWjYBg)