---
title: pthread_mutexattr_setprioceiling(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/pthread_mutexattr_setprioceiling"
---

# pthread_mutexattr_setprioceiling(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

pthread_mutexattr_getprioceiling, pthread_mutexattr_setprioceiling - get and set the prioceiling attribute of the mutex attributes object ( **REALTIME THREADS** )

## Synopsis

**#include <[pthread.h](https://linux.die.net/include/pthread.h)>  
**

int pthread_mutexattr_getprioceiling(const pthread_mutexattr_t *  
restrict *attr* **, int *restrict** *prioceiling* **);  
** int pthread_mutexattr_setprioceiling(pthread_mutexattr_t * *attr* **,  
** int *prioceiling* **);  
**

## Description

The *pthread_mutexattr_getprioceiling* () and *pthread_mutexattr_setprioceiling* () functions, respectively, shall get and set the priority ceiling attribute of a mutex attributes object pointed to by *attr* which was previously created by the function *pthread_mutexattr_init* ().

The *prioceiling* attribute contains the priority ceiling of initialized mutexes. The values of *prioceiling* are within the maximum range of priorities defined by SCHED_FIFO.

The *prioceiling* attribute defines the priority ceiling of initialized mutexes, which is the minimum priority level at which the critical section guarded by the mutex is executed. In order to avoid priority inversion, the priority ceiling of the mutex shall be set to a priority higher than or equal to the highest priority of all the threads that may lock that mutex. The values of *prioceiling* are within the maximum range of priorities defined under the SCHED_FIFO scheduling policy.

## Return Value

Upon successful completion, the *pthread_mutexattr_getprioceiling* () and *pthread_mutexattr_setprioceiling* () functions shall return zero; otherwise, an error number shall be returned to indicate the error.

## Errors

The *pthread_mutexattr_getprioceiling* () and *pthread_mutexattr_setprioceiling* () functions may fail if:

**EINVAL**
: The value specified by *attr* or *prioceiling* is invalid.

**EPERM**
: The caller does not have the privilege to perform the operation.

These functions shall not return an error code of [EINTR].

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

None.

## Future Directions

None.

## See Also

*pthread_cond_destroy* (), *pthread_create* (), *pthread_mutex_destroy* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[pthread.h](https://linux.die.net/include/pthread.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[pthread_setschedparam](https://linux.die.net/man/3/pthread_setschedparam)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJous-FkCYFNoj259u2DYqM&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRsptfp-Uzw_zPrn7tLlFUEuiMvFZgWAu7zw3E94K5kphJA6OZz7bnQlwnkFzbAGmAy8pFGjAsqwuIeoy0-TEA4_CD_pg)