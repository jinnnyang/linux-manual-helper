---
title: "tcatest(1): test cases of abstract database API - Linux man pagetemu"
source: "https://linux.die.net/man/1/tcatest"
---

# tcatest(1) - Linux man page

## Name

tcatest - test cases of the abstract database API

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGWWEUcOSBjrQ86Ycx87Njw&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/90135842-44da-11f1-9b9c-0a580aa916c2_q100.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/90135842-44da-11f1-9b9c-0a580aa916c2_q100.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT7AQq-LGBVxaEjNAy98oHG8Vdu2tkHPS05WvlFkcKXt-dm3FJodP7hpZmWkRbkLlJ9b_O-zSCKIpHfkCd3ucaWJrjZ7g)

The command ' **tcatest** ' is a utility for facility test and performance test. This command is used in the following format. ' *name* ' specifies the database name. ' *rnum* ' specifies the number of iterations. ' *tnum* ' specifies the number of transactions.

> **tcatest write *name ***rnum******
> 
> > Store records with keys of 8 bytes. They change as '00000001', '00000002'...
> 
> **tcatest read *name***
> 
> > Retrieve all records of the database above.
> 
> **tcatest remove *name***
> 
> > Remove all records of the database above.
> 
> **tcatest rcat *name ***rnum******
> 
> > Store records with partway duplicated keys using concatenate mode.
> 
> **tcatest misc *name ***rnum******
> 
> > Perform miscellaneous test of various operations.
> 
> **tcatest wicked *name ***rnum******
> 
> > Perform updating operations of list and map selected at random.
> 
> **tcatest compare *name ***tnum ***rnum*********
> 
> > Perform comparison test of database schema.

This command returns 0 on success, another on failure.

## See Also

***[tcamgr](https://linux.die.net/man/1/tcamgr)** (1)* , ***[tcadb](https://linux.die.net/man/3/tcadb)** (3)* , ***[tokyocabinet](https://linux.die.net/man/3/tokyocabinet)** (3)*