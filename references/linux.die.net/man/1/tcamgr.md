---
title: "tcamgr(1): utility of abstract database API - Linux man pagetemu"
source: "https://linux.die.net/man/1/tcamgr"
---

# tcamgr(1) - Linux man page

## Name

tcamgr - the command line utility of the abstract database API

## Description

The command ' **tcamgr** ' is a utility for test and debugging of the abstract database API and its applications. ' *name* ' specifies the name of a database. ' *key* ' specifies the key of a record. ' *value* ' specifies the value of a record. ' *params* ' specifies the tuning parameters. ' *func* ' specifies the name of a function. ' *arg* ' specifies the arguments of the function. ' *dest* ' specifies the path of the destination file.

> **tcamgr create *name***
> 
> > Create a database file.
> 
> **tcamgr inform *name***
> 
> > Print miscellaneous information to the standard output.
> 
> **tcamgr put** [ **-sx** ] [ **-sep *chr*** ] [ **-dk** | **-dc** | **-dai** | **-dad** ] ***name ***key ***value*********
> 
> > Store a record.
> 
> **tcamgr out** [ **-sx** ] [ **-sep *chr*** ] ***name ***key******
> 
> > Remove a record.
> 
> **tcamgr get** [ **-sx** ] [ **-sep *chr*** ] [ **-px** ] [ **-pz** ] ***name ***key******
> 
> > Print the value of a record.
> 
> **tcamgr list** [ **-sep *chr*** ] [ **-m *num*** ] [ **-pv** ] [ **-px** ] [ **-fm *str*** ] ***name***
> 
> > Print keys of all records, separated by line feeds.
> 
> **tcamgr optimize *name ***params******
> 
> > Optimize a database file.
> 
> **tcamgr misc** [ **-sx** ] [ **-sep *chr*** ] [ **-px** ] ***name ***func****** [ ***arg **...***** ]
> 
> > Call a versatile function for miscellaneous operations.
> 
> **tcamgr map** [ **-fm *str*** ] ***name ***dest******
> 
> > Map records into another B+ tree database.
> 
> **tcamgr version**
> 
> > Print the version information of Tokyo Cabinet.

Options feature the following.

> **-sx** : the input data is evaluated as a hexadecimal data string.  
> **-sep *chr*** : specify the separator of the input data.  
> **-dk** : use the function 'tcadbputkeep' instead of 'tcadbput'.  
> **-dc** : use the function 'tcadbputcat' instead of 'tcadbput'.  
> **-dai** : use the function 'tcadbaddint' instead of 'tcadbput'.  
> **-dad** : use the function 'tcadbadddouble' instead of 'tcadbput'.  
> **-px** : the output data is converted into a hexadecimal data string.  
> **-pz** : do not append line feed at the end of the output.  
> **-m *num*** : specify the maximum number of the output.  
> **-pv** : print values of records also.  
> **-fm *str*** : specify the prefix of keys.

This command returns 0 on success, another on failure.

## See Also

***[tcatest](https://linux.die.net/man/1/tcatest)** (1)* , ***[tcadb](https://linux.die.net/man/3/tcadb)** (3)* , ***[tokyocabinet](https://linux.die.net/man/3/tokyocabinet)** (3)*

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGWWEUcOSBjrQ86Ycx87Njw&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/c2c59204-44a9-11f1-8fd6-0a580aae531e_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/c2c59204-44a9-11f1-8fd6-0a580aae531e_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRRXCQqoezna5AoOYMiTIVzQWVj2EH-dARRnIV2S3wlGlym9qb33dQ7XGsCF4MPhVxsO4C_DaRBOrS0vajb--c9Vlunyg)