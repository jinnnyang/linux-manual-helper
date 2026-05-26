---
title: avc_cleanup(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/avc_cleanup"
---

# avc_cleanup(3) - Linux man page

## Name

avc_open, avc_destroy, avc_reset, avc_cleanup - userspace SELinux AVC setup and teardown.

## Synopsis

**#include <selinux/selinux.h>**

**#include <selinux/avc.h>**

**int avc_open(struct selinux_opt *** *options* **, unsigned** *nopt* **);**

**void avc_destroy(void);**

**int avc_reset(void);**

**void avc_cleanup(void);**

## Description

**avc_open** initializes the userspace AVC and must be called before any other AVC operation can be performed.

**avc_destroy** destroys the userspace AVC, freeing all internal memory structures. After this call has been made, **avc_open** must be called again before any AVC operations can be performed.

**avc_reset** flushes the userspace AVC, causing it to forget any cached access decisions. The userspace AVC normally calls this function automatically when needed, see **NETLINK NOTIFICATION** below.

**avc_cleanup** attempts to free unused memory within the userspace AVC, but does not flush any cached access decisions. Under normal operation, calling this function should not be necessary.

## Options

The userspace AVC obeys callbacks set via ***[selinux_set_callback](https://linux.die.net/man/3/selinux_set_callback)** (3)* , in particular the logging and audit callbacks.

The options which may be passed to **avc_open** include the following:

**AVC_OPT_SETENFORCE**
: This option forces the userspace AVC into enforcing mode if the option value is non-NULL; permissive mode otherwise. The system enforcing mode will be ignored.

## Netlink Notification

Beginning with version 2.6.4, the Linux kernel supports SELinux status change notification via netlink. Two message types are currently implemented, indicating changes to the enforcing mode and to the loaded policy in the kernel, respectively. The userspace AVC listens for these messages and takes the appropriate action, modifying the behavior of ***[avc_has_perm](https://linux.die.net/man/3/avc_has_perm)** (3)* to reflect the current enforcing mode and flushing the cache on receipt of a policy load notification. Audit messages are produced when netlink notifications are processed.

## Return Value

Functions with a return value return zero on success. On error, -1 is returned and *errno* is set appropriately.

## Author

Eamon Walsh <[ewalsh@tycho.nsa.gov](mailto:ewalsh@tycho.nsa.gov)>

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[avc_has_perm](https://linux.die.net/man/3/avc_has_perm)** (3)* , ***[avc_context_to_sid](https://linux.die.net/man/3/avc_context_to_sid)** (3)* , ***[avc_cache_stats](https://linux.die.net/man/3/avc_cache_stats)** (3)* , ***[avc_add_callback](https://linux.die.net/man/3/avc_add_callback)** (3)* , ***[selinux_set_callback](https://linux.die.net/man/3/selinux_set_callback)** (3)* , ***[security_compute_av](https://linux.die.net/man/3/security_compute_av)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECGiuow1JX6WIUyXrY8PxVM&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR_c62H5VeIMERr8hRA9dzOxWrujEOeBHET5Z7okkVNjiDWDgw3zH6KMUiYelRY9sxM_Gy5QhG-ke8Hyzk4JAF_BXcZEg)