---
title: tcbmttest(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/tcbmttest"
---

# tcbmttest(1) - Linux man page

## Name

tcbmttest - test cases of the B+ tree database API

## Description

The command ' **tcbmttest** ' is a utility for facility test and performance test. This command is used in the following format. ' *path* ' specifies the path of a database file. ' *tnum* ' specifies the number of running threads. ' *rnum* ' specifies the number of iterations. ' *lmemb* ' specifies the number of members in each leaf page. ' *nmemb* ' specifies the number of members in each non-leaf page. ' *bnum* ' specifies the number of buckets. ' *apow* ' specifies the power of the alignment. ' *fpow* ' specifies the power of the free block pool.

> **tcbmttest write** [ **-tl** ] [ **-td** | **-tb** | **-tt** | **-tx** ] [ **-xm *num*** ] [ **-df *num*** ] [ **-nl** | **-nb** ] [ **-rnd** ] ***path ***tnum ***rnum********* [ ***lmemb*** [ ***nmemb*** [ ***bnum*** [ ***apow*** [ ***fpow*** ]]]]]
> 
> > Store records with keys of 8 bytes. They change as '00000001', '00000002'...
> 
> **tcbmttest read** [ **-xm *num*** ] [ **-df *num*** ] [ **-nl** | **-nb** ] [ **-wb** ] [ **-rnd** ] ***path ***tnum******
> 
> > Retrieve all records of the database above.
> 
> **tcbmttest remove** [ **-xm *num*** ] [ **-df *num*** ] [ **-nl** | **-nb** ] [ **-rnd** ] ***path ***tnum******
> 
> > Remove all records of the database above.
> 
> **tcbmttest wicked** [ **-tl** ] [ **-td** | **-tb** | **-tt** | **-tx** ] [ **-nl** | **-nb** ] [ **-nc** ] ***path ***tnum ***rnum*********
> 
> > Perform updating operations selected at random.
> 
> **tcbmttest typical** [ **-tl** ] [ **-td** | **-tb** | **-tt** | **-tx** ] [ **-xm *num*** ] [ **-df *num*** ] [ **-nl** | **-nb** ] [ **-nc** ] [ **-rr *num*** ] ***path ***tnum ***rnum********* [ ***lmemb*** [ ***nmemb*** [ ***bnum*** [ ***apow*** [ ***fpow*** ]]]]]
> 
> > Perform typical operations selected at random.
> 
> **tcbmttest race** [ **-tl** ] [ **-td** | **-tb** | **-tt** | **-tx** ] [ **-xm *num*** ] [ **-df *num*** ] [ **-nl** | **-nb** ] ***path ***tnum ***rnum********* [ ***lmemb*** [ ***nmemb*** [ ***bnum*** [ ***apow*** [ ***fpow*** ]]]]]
> 
> > Perform race condition test.

Options feature the following.

> **-tl** : enable the option 'BDBTLARGE'.  
> **-td** : enable the option 'BDBTDEFLATE'.  
> **-tb** : enable the option 'BDBTBZIP'.  
> **-tt** : enable the option 'BDBTTCBS'.  
> **-tx** : enable the option 'BDBTEXCODEC'.  
> **-xm *num*** : specify the size of the extra mapped memory.  
> **-df *num*** : specify the unit step number of auto defragmentation.  
> **-nl** : enable the option 'BDBNOLCK'.  
> **-nb** : enable the option 'BDBLCKNB'.  
> **-rnd** : select keys at random.  
> **-wb** : use the function 'tchdbget3' instead of 'tchdbget'.  
> **-nc** : omit the comparison test.  
> **-rr *num*** : specify the ratio of reading operation by percentage.

This command returns 0 on success, another on failure.

## See Also

***[tcbtest](https://linux.die.net/man/1/tcbtest)** (1)* , ***[tcbmgr](https://linux.die.net/man/1/tcbmgr)** (1)* , ***[tcbdb](https://linux.die.net/man/3/tcbdb)** (3)* , ***[tokyocabinet](https://linux.die.net/man/3/tokyocabinet)** (3)*

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGWWEUcOSBjrQ86Ycx87Njw&pixel=true) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQAUA4rkufD3DMhRCEUXe1QOuVoxfWoK-aBETvl2JMPwZvVzEH0Rm7S-UeiS4VM2eDb76VmL-qMSinRBiEfadxS_qJ8rA)