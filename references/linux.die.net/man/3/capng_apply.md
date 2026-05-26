---
title: capng_apply(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/capng_apply"
---

# capng_apply(3) - Linux man page

## Name

capng_apply - apply the stored capabilities settings

## Synopsis

**#include <cap-ng.h>**

int capng_apply(capng_select_t set);

## Description

capng_apply will transfer the specified internal posix capabilities settings to the kernel. The options are CAPNG_SELECT_CAPS for the traditional capabilities, CAPNG_SELECT_BOUNDS for the bounding set, or CAPNG_SELECT_BOTH if transferring both is desired.

## Return Value

This returns 0 on success and -1 on failure.

## Notes

If you are doing multi-threaded programming, calling this function will only set capabilities on the calling thread. All other threads are unaffected. If you want to set overall capabilities for a multi-threaded process, you will need to do that before creating any threads. See the capset syscall for more information on this topic.

## See Also

***[capset](https://linux.die.net/man/2/capset)** (2)* , ***[capng_update](https://linux.die.net/man/3/capng_update)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb

## Referenced By

**[capng_change_id](https://linux.die.net/man/3/capng_change_id)** (3), **[capng_lock](https://linux.die.net/man/3/capng_lock)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMFnWH0SumHeiT_AiJlGz_8&pixel=true) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/28049706-1288-4932-a370-3745da1bf167.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/28049706-1288-4932-a370-3745da1bf167.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/c38e20c4-eb8b-4028-a427-e58aa1f233f7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c38e20c4-eb8b-4028-a427-e58aa1f233f7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSeMGYdA_ZQ_l-U_WjQQb-pGs6guEpyIgotv9bZdXAZaVobqm8dOsdTpLl3eCZ1iG-odKPt660LhQJQiU_nzbAAZ5MEAA)