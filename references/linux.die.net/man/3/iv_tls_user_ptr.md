---
title: iv_tls_user_ptr(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/iv_tls_user_ptr"
---

# iv_tls_user_ptr(3) - Linux man page

## Name

iv_tls_user_register, iv_tls_user_ptr - thread-local storage handling for ivykis modules

## Synopsis

**#include <iv_tls.h>**

```
struct iv_tls_user {
        size_t          sizeof_state;
        void            (*init_thread)(void *st);
        void            (*deinit_thread)(void *st);
};
```

**void iv_tls_user_register(struct iv_tls_user *** *tu* **);**  
**void *iv_tls_user_ptr(struct iv_tls_user *** *tu* **);**

## Description

The **iv_tls** interface provides thread-local storage handling to **ivykis** modules.

An ivykis module can arrange for an amount of memory to be allocated for its use in each ivykis thread by calling **iv_tls_user_register.** This must be done before any calls to **iv_init** have been made in this process, and is typically done from a module initialization function marked as a constructor function.

The **->sizeof_state** member of the passed-in structure indicates how many bytes of memory the module wants allocated for its use in every ivykis thread.

When a thread calls **iv_init, ->sizeof_state** bytes of memory will be allocated for use by this module in that thread, and initialised to zero. A pointer to this memory area can be obtained by calling **iv_tls_user_ptr** (which returns NULL in non-ivykis threads).

If the specified **->init_thread** function pointer is not NULL, it will be invoked at the end of **iv_init,** with its argument pointing to this thread's memory area allocation for this module.

If **->deinit_thread** is not NULL, it will be invoked at the start of **iv_deinit,** or if the thread fails to call **iv_deinit** before terminating, at thread termination time. The argument passed into **->deinit_thread** is the same as for **->init_thread.**

It is permitted to call any ivykis API functions from the **->init_thread** and **->deinit_thread** callbacks.

There is no explicit serialization on calls to **->init_thread** and **->deinit_thread.**

Care must be taken when calling **iv_tls_user_ptr** from a signal handler, as there is a time window where it will return a non-NULL value before **->init_thread** or after **->deinit_thread** have been called.

Use of **iv_tls** for managing thread-local state is preferred over direct use of the **__thread** keyword, as not all platforms that ivykis runs on provide the **__thread** keyword.

Use of **iv_tls** for managing thread-local state is preferred over direct use of the **pthread_key_create** and **pthread_setspecific** APIs, as **iv_tls** provides a thread init hook as well as a destructor hook, and properly sequences **->init_thread** and **->deinit_thread** calls with core ivykis initialization and cleanup.

## See Also

***[iv_init](https://linux.die.net/man/3/iv_init)** (3)* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELkMagop7H-y3aG6_9nckw8&pixel=true) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0cc10aed27cf41fe9b4f25c96e273a65-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0cc10aed27cf41fe9b4f25c96e273a65-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRunHBiKg7KIvSqpGYA94QASuQ_NvxLcU9gJIAZv6LCww0kEJBovEdzfzOgIL7TaX0edq78rFSIg9VYqKISjsx9l85bPA)