---
title: "iv_signal_register(3): ivykis signal handling - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/iv_signal_register"
---

# iv_signal_register(3) - Linux man page

## Name

IV_SIGNAL_INIT, iv_signal_register, iv_signal_unregister - ivykis signal handling

## Synopsis

**#include <iv_signal.h>**

```
struct iv_signal {
        int             signum;
        unsigned int    flags;
        void            *cookie;
        void            (*handler)(void *);
};
```

**void IV_SIGNAL_INIT(struct iv_signal *** *this* **);**  
**int iv_signal_register(struct iv_signal *** *this* **);**  
**void iv_signal_unregister(struct iv_signal *** *this* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEM9_pzzv6b6gp0LCMe6vE2A&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTkGruHgQN4fK_p9Lc_xkshv10ufQkPl6esvlJFGGqoM4ON7lLa5SCMjLNL3d93Yecla99TgRMQLxiNVxuyaAbxM5e0CA) **iv_signal** provides a way for ***[ivykis](https://linux.die.net/man/3/ivykis)** (3)* applications to handle POSIX signals, by integrating them with the ivykis event loop.

An ivykis application desiring signal notification registers a **struct iv_signal** object by calling **iv_signal_register,** after having initialised it with **IV_SIGNAL_INIT** and subsequently having filled in the **->signum, ->cookie** and **->handler** members.

Once the signal indicated by **->signum** is delivered to any thread in the current process, the callback specified by **->handler** is scheduled to be called in the thread that the **struct iv_signal** object was registered in, with **->cookie** as its sole argument.

If the same signal arrives again while the callback function is still running, the callback function is guaranteed to be called again after it returns.

It is permitted to register multiple **struct iv_signal** objects for the same signal number. If all such objects are registered with **IV_SIGNAL_FLAG_EXCLUSIVE** in **->flags** unset, then all objects will have their callback functions called upon arrival of the signal, in no guaranteed order.

Invoking callback functions stops at the first **struct iv_signal** object with **IV_SIGNAL_FLAG_EXCLUSIVE** in **->flags** set, so that if all objects have **IV_SIGNAL_FLAG_EXCLUSIVE** set, only one callback function will be invoked.

To deinitialize a **struct iv_signal** object, call **iv_signal_unregister** from the same thread that **iv_signal_register** was called from on that object.

It is permitted to unregister a **struct iv_signal** object from any ivykis callback function in the thread it was registered in, including from a callback function triggered by this object, and it is permitted to free the memory corresponding to an unregistered object from its own callback function.

It is guaranteed that signals delivered to child processes that were created by ***[fork](https://linux.die.net/man/2/fork)** (2)* but that have not yet called ***[execve](https://linux.die.net/man/2/execve)** (2)* will not cause **iv_signal** callbacks to be invoked in the parent process.

Internally, **iv_signal** is implemented using ***[iv_event_raw](https://linux.die.net/man/3/iv_event_raw)** (3)* .

## See Also

***[ivykis](https://linux.die.net/man/3/ivykis)** (3)* , ***[iv_event_raw](https://linux.die.net/man/3/iv_event_raw)** (3)* , ***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEM9_pzzv6b6gp0LCMe6vE2A&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)