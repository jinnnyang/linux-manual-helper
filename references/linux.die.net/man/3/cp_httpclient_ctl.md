---
title: "cp_httpclient_ctl(3): http client api - Linux man pagetemu"
source: "https://linux.die.net/man/3/cp_httpclient_ctl"
---

# cp_httpclient_ctl(3) - Linux man page

## Name

cp_httpclient_ctl, cp_httpclient_ctl_create, cp_httpclient_ctl_destroy, cp_httpcilent_ctl_get_pollfds - http client api

## Synopsis

#include <[sys/poll.h](https://linux.die.net/include/sys/poll.h)>  
#include <cprops/httpclient.h>

**cp_httpclient_ctl *cp_httpclient_ctl_create(int** *background* **);  
void cp_httpclient_ctl_destroy(cp_httpclient_ctl *** *ctl* **);**

**struct pollfd ***

: 
  **cp_httpclient_ctl_get_pollfds(cp_httpclient_ctl *** *ctl* **, int *** *num* **);**
  
  On systems without **[poll](https://linux.die.net/man/2/poll)** (2)
  
  #include <[sys/select.h](https://linux.die.net/include/sys/select.h)>

#include <cprops/httpclient.h>

**fd_set ***
: **cp_httpclient_ctl_get_read_fd_set(cp_httpclient_ctl *** *ctl* **, int *** *num* **);**

**fd_set ***
: **cp_httpclient_ctl_get_write_fd_set(cp_httpclient_ctl *** *ctl* **, int *** *num* **);**

## Description

The default fetch functions group all http requests in one of two execution stacks - the asynchronous transfer stack or the asynchronous background transfer stack which differs in that requests are executed in a separate thread. Applications may require processing requests in separate groups, or on machines with multiple cpus, it may be desireable to process requests in multiple background threads.

**cp_httpclient_ctl_create** creates a new execution stack. The *background* parameter determines the number of threads made available for processing requests. If *background* is 1, a background thread is started to process requests on the created controller. If *background* is 2 or higher, a thread pool is created to process requests with the parameter value used as the maximal pool size. If *background* is zero, no additional threads are started, and requests must be driven by calls to **[cp_httpclient_fetch_ctl_exec](https://linux.die.net/man/3/cp_httpclient_fetch_ctl_exec)** (3). In this case applications should poll on the struct pollfd array returned by **cp_httpclient_ctl_get_pollfds** with a non-zero value to prevent spinning on the call to cp_httpclient_ctl_exec. If not NULL, the *num* parameter to cp_httpclient_ctl_get_pollfds is set to the number of entries in the struct pollfd array.

**cp_httpclient_ctl_destroy** stops any threads associated with a cp_httpclient_ctl object and performs clean up.

## Return Value

**cp_httpclient_ctl_create** returns a newly allocated cp_httpclient_ctl object on success or NULL on memory allocation failure.

**cp_httpclient_ctl_get_pollfds** returns an array of struct pollfd objects which may be used in a call to **[poll](https://linux.die.net/man/2/poll)** (2) or NULL on a memory allocation failure or if the transfer control stack contains no entries. In addition, if not NULL the *num* parameter is set to the number of entries in the array.

On systems where **[poll](https://linux.die.net/man/2/poll)** (2) is unavailable, the **cp_httpclient_ctl_get_read_fd_set** and **cp_httpclient_ctl_get_write_fd_set** are defined instead. These functions return a pointer to an fd_set structure set with the applicable file descriptors, which may be used in a call to select(). In this case the *num* parameter is set to the value largest file descriptor in the set rather than to the total number of file descriptors.

## See Also

**[cp_httpclient_fetch_ctl](https://linux.die.net/man/3/cp_httpclient_fetch_ctl)** (3), **[cp_httpclient_fetch_ctl_exec](https://linux.die.net/man/3/cp_httpclient_fetch_ctl_exec)** (3)

## Referenced By

**[cp_httpclient](https://linux.die.net/man/3/cp_httpclient)** (3), **[cp_httpclient_fetch](https://linux.die.net/man/3/cp_httpclient_fetch)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEE_YGFEd8dpgucpQIWcRTUo&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSP8Pk8DLQI-A14kk1VsBlVyQm6Ounz_cQQClJi4ZxjPu_HFP6rLsfcYnJmmDi90976ZDi3CeoFHnfwp6RAI-BM426kMQ)