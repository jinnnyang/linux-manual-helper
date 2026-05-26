---
title: cp_httpclient_ctl_get_write_fd_set(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_httpclient_ctl_get_write_fd_set"
---

# cp_httpclient_ctl_get_write_fd_set(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJdpG92WXPd2ZYYX7dNkKUU&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR3NHJXB7_PmKM8LgOJTSADVuo5zt2rXBGah8qykdunT65Nc7MasjeXyVhTDx0WEv3GN2f0rULL6L3XoN-zRo1T4pEVJQ)