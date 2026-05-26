---
title: cospropertyservice_propertynamesiterator(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cospropertyservice_propertynamesiterator"
---

# cospropertyservice_propertynamesiterator(3) - Linux man page

## Name

CosPropertyService_PropertyNamesIterator - This module implements the OMG CosPropertyService::PropertyNamesIterator interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosProperty/include/CosPropertyService.hrl").*

## Exports

reset(Iterator) -> ok

> Types:
> : 
>   Iterator = #objref

> This operation resets the position to the first property name.

next_one(Iterator) -> Reply

> Types:
> : 
>   Iterator = #objref  
>   Reply = {boolean(), Name}  
>   Name = string()

> This operation returns true if a Property Name exists at the current position and the out parameter is a valid Property Name. If false is returned the out parameter is a non-valid Property Name.

next_n(Iterator, HowMany) -> Reply

> Types:
> : 
>   Iterator = #objref  
>   HowMany = long()  
>   Reply = {boolean(), [Name]}  
>   Name = string()

> This operation returns true if the requested number of Property Names can be delivered and there are additional property names. If false is returned a sequence of max *HowMany* property names will be returned and no more Property Names can be delivered.

destroy(Iterator) -> ok

> Types:
> : 
>   Iterator = #objref

> This operation will terminate the Iterator and all subsequent calls will fail.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDY1Hb8VJ8q9yJr81MhD28s&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRsJ205Ymv2EoVzQ9TxKgdw9JS8xtNLvLESXOaVR9SV39PthbZCUr1Y6lHAGOvpYNsKpUR81jaqfEjjQM8XXdLC8lMoaA)