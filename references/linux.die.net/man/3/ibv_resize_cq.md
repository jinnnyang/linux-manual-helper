---
title: "ibv_resize_cq(3): resize completion queue - Linux man pagetemu"
source: "https://linux.die.net/man/3/ibv_resize_cq"
---

# ibv_resize_cq(3) - Linux man page

## Name

ibv_resize_cq - resize a completion queue (CQ)

## Synopsis

```
#include <infiniband/verbs.h>
int ibv_resize_cq(struct ibv_cq *cq, int cqe);
```

## Description

**ibv_resize_cq()** resizes the completion queue (CQ) *cq* to have at least *cqe* entries. *cqe* must be at least the number of unpolled entries in the CQ *cq.* If *cqe* is a valid value less than the current CQ size, **ibv_resize_cq()** may not do anything, since this function is only guaranteed to resize the CQ to a size at least as big as the requested size.

## Return Value

**ibv_resize_cq()** returns 0 on success, or the value of errno on failure (which indicates the failure reason).

## Notes

**ibv_resize_cq()** may assign a CQ size greater than or equal to the requested size. The cqe member of *cq* will be updated to the actual size.

## See Also

***[ibv_create_cq](https://linux.die.net/man/3/ibv_create_cq)** (3) **[ibv_destroy_cq](https://linux.die.net/man/3/ibv_destroy_cq)** (3)*

## Authors

Dotan Barak <[dotanba@gmail.com](mailto:dotanba@gmail.com)>

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENk8o_gqr2ILJedgxLnlAWg&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS-XV9FqEN4HDV2ybfPM2hUxHWjC4YO04QysspR--XiZAZ9aKs7aCjxccGeN6UsGCDAtkwAMRwcnUJTNQygOHY8wcRZwg)