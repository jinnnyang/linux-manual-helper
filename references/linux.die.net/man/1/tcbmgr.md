---
title: "tcbmgr(1): utility of B+ tree database API - Linux man pagetemu"
source: "https://linux.die.net/man/1/tcbmgr"
---

# tcbmgr(1) - Linux man page

## Name

tcbmgr - the command line utility of the B+ tree database API

## Description

The command ' **tcbmgr** ' is a utility for test and debugging of the B+ tree database API and its applications. ' *path* ' specifies the path of a database file. ' *lmemb* ' specifies the number of members in each leaf page. ' *nmemb* ' specifies the number of members in each non-leaf page. ' *bnum* ' specifies the number of buckets. ' *apow* ' specifies the power of the alignment. ' *fpow* ' specifies the power of the free block pool. ' *key* ' specifies the key of a record. ' *value* ' specifies the value of a record. ' *file* ' specifies the input file.

> **tcbmgr create** [ **-cd** | **-ci** | **-cj** ] [ **-tl** ] [ **-td** | **-tb** | **-tt** | **-tx** ] ***path*** [ ***lmemb*** [ ***nmemb*** [ ***bnum*** [ ***apow*** [ ***fpow*** ]]]]]
> 
> > Create a database file.
> 
> **tcbmgr inform** [ **-nl** | **-nb** ] ***path***
> 
> > Print miscellaneous information to the standard output.
> 
> **tcbmgr put** [ **-cd** | **-ci** | **-cj** ] [ **-nl** | **-nb** ] [ **-sx** ] [ **-dk** | **-dc** | **-dd** | **-db** | **-dai** | **-dad** ] ***path ***key ***value*********
> 
> > Store a record.
> 
> **tcbmgr out** [ **-cd** | **-ci** | **-cj** ] [ **-nl** | **-nb** ] [ **-sx** ] ***path ***key******
> 
> > Remove a record.
> 
> **tcbmgr get** [ **-cd** | **-ci** | **-cj** ] [ **-nl** | **-nb** ] [ **-sx** ] [ **-px** ] [ **-pz** ] ***path ***key******
> 
> > Print the value of a record.
> 
> **tcbmgr list** [ **-cd** | **-ci** | **-cj** ] [ **-nl** | **-nb** ] [ **-m *num*** ] [ **-bk** ] [ **-pv** ] [ **-px** ] [ **-j *str*** ] [ **-rb *bkey ***ekey****** ][ **-fm *str*** ] ***path***
> 
> > Print keys of all records, separated by line feeds.
> 
> **tcbmgr optimize** [ **-cd** | **-ci** | **-cj** ] [ **-tl** ] [ **-td** | **-tb** | **-tt** | **-tx** ] [ **-tz** ] [ **-nl** | **-nb** ] [ **-df** ] ***path*** [ ***lmemb*** [ ***nmemb*** [ ***bnum*** [ ***apow*** [ ***fpow*** ]]]]]
> 
> > Optimize a database file.
> 
> **tcbmgr importtsv** [ **-nl** | **-nb** ] [ **-sc** ] ***path*** [ ***file*** ]
> 
> > Store records of TSV in each line of a file.
> 
> **tcbmgr version**
> 
> > Print the version information of Tokyo Cabinet.

Options feature the following.

> **-cd** : use the comparison function 'tccmpdecimal'.  
> **-ci** : use the comparison function 'tccmpint32'.  
> **-cj** : use the comparison function 'tccmpint64'.  
> **-tl** : enable the option 'BDBTLARGE'.  
> **-td** : enable the option 'BDBTDEFLATE'.  
> **-tb** : enable the option 'BDBTBZIP'.  
> **-tt** : enable the option 'BDBTTCBS'.  
> **-tx** : enable the option 'BDBTEXCODEC'.  
> **-nl** : enable the option 'BDBNOLCK'.  
> **-nb** : enable the option 'BDBLCKNB'.  
> **-sx** : the input data is evaluated as a hexadecimal data string.  
> **-dk** : use the function 'tcbdbputkeep' instead of 'tcbdbput'.  
> **-dc** : use the function 'tcbdbputcat' instead of 'tcbdbput'.  
> **-dd** : use the function 'tcbdbputdup' instead of 'tcbdbput'.  
> **-db** : use the function 'tcbdbputdupback' instead of 'tcbdbput'.  
> **-dai** : use the function 'tcbdbaddint' instead of 'tcbdbput'.  
> **-dad** : use the function 'tcbdbadddouble' instead of 'tcbdbput'.  
> **-px** : the output data is converted into a hexadecimal data string.  
> **-pz** : do not append line feed at the end of the output.  
> **-m *num*** : specify the maximum number of the output.  
> **-bk** : perform backword scanning.  
> **-pv** : print values of records also.  
> **-j *str*** : specify the key where the cursor jump to.  
> **-rb *bkey*** *ekey* : specify the range of keys.  
> **-fm *str*** : specify the prefix of keys.  
> **-tz** : enable the option 'UINT8_MAX'.  
> **-df** : perform defragmentation only.  
> **-sc** : normalize keys as lower cases.

This command returns 0 on success, another on failure.

## See Also

***[tcbtest](https://linux.die.net/man/1/tcbtest)** (1)* , ***[tcbmttest](https://linux.die.net/man/1/tcbmttest)** (1)* , ***[tcbdb](https://linux.die.net/man/3/tcbdb)** (3)* , ***[tokyocabinet](https://linux.die.net/man/3/tokyocabinet)** (3)*

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGWWEUcOSBjrQ86Ycx87Njw&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/9358e43c-446b-11f1-853c-0a580aa82188_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/9358e43c-446b-11f1-853c-0a580aa82188_q100.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQzIuXMv_uTuKQfLv88dJNID-giVA61EWVKH8z-xr80KByAmyyLD_C5E88jEB1Xoi9rZvHgIlzqRX7jtA4HyMS3xIWqEg)