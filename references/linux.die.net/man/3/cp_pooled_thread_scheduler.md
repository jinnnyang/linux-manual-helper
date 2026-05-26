---
title: cp_pooled_thread_scheduler(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/cp_pooled_thread_scheduler"
---

# cp_pooled_thread_scheduler(3) - Linux man page

## Name

cp_pooled_thread_scheduler - a load balancing component for pooled threads

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDE6WK_9C1a5TrTVjnDlA2s&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSuomQwImTp9I3T6ugcv-odKdObkwHS7aa5CbSa7Dj-Nw_m1zG5HnC30OxoO6D2GDGkQy6rd3SE5BU4iXrdthWVKVNc5A)

#include <cprops/thread.h>

**cp_pooled_thread_scheduler ***

: 
  **cp_pooled_thread_scheduler_create(cp_thread_pool *** *pool* **);**
  
  **void cp_pooled_thread_scheduler_destroy(**
: 
  **cp_pooled_thread_scheduler *** *scheduler* **);**
  
  **void cp_pooled_thread_scheduler_register_client( cp_pooled_thread_scheduler *** *scheduler* **, cp_pooled_thread_client_interface** **"* **client** *);*

## Description

The pooled cp_thread scheduler interface is meant for use by clients who require a variable number of threads. Each such component should create an instance of cp_pooled_thread_client_interface and use the api functions to get threads from the underlying cp_thread_pool. To use the scheduler,

o create a thread pool  
o instantiate the scheduler with the thread pool  
o create cp_pooled_thread_client_interfaces instances describing the

actions to be load balanced
o register the client interface instances with the scheduler.

**cp_pooled_thread_scheduler_create** creates a scheduler instance for the specified *pool* . **cp_pooled_thread_scheduler_destroy** performs cleanup of scheduler instances. **cp_pooled_thread_scheduler_register_client** registers a client with the scheduler.

## Example

```
cp_pooled_thread_scheduler  *main_scheduler;
...
component_a_start(component_a *a, ...)
{
    a->scheduler_interface =
        cp_pooled_thread_client_interface_create(main_scheduler, a,
            2, 10, component_a_report_load, component_a_stop_thread,
            component_a_thread_run, a);

     ...

    for (i = 0; i < a->scheduler_interface->min; i++)
        cp_pooled_thread_client_get(a->scheduler_interface);
}

component_b_start(component_b *b, ...)
{
    b->scheduler_interface =
        cp_pooled_thread_client_interface_create(main_scheduler, b,
            2, 10, component_a_report_load, component_a_stop_thread,
            component_a_thread_run, b);

     ...

    for (i = 0; i < b->scheduler_interface->min; i++)
        cp_pooled_thread_client_get(b->scheduler_interface);
}

In this example, the cp_threads for component_a and component_b will be
managed jointly, since their cp_pooled_thread_client_interface *'s have
the same  cp_pooled_thread_scheduler  *.
```

## See Also

**[cp_thread_pool](https://linux.die.net/man/3/cp_thread_pool)** (3), **[cp_pooled_thread_client_interface](https://linux.die.net/man/3/cp_pooled_thread_client_interface)** (3)

## Referenced By

**[cp_thread](https://linux.die.net/man/3/cp_thread)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDE6WK_9C1a5TrTVjnDlA2s&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR6c6KnRgyT8ZGzE0O-79ZXKCBhI3UlnX0N-bWlkaQhNdYTznfi1F2E5VfpE_i-AcoWuYaRCfgNYAP7L1Ao6Ux2Ze0upA)