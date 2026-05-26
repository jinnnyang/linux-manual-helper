---
title: mq_receive(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/mq_receive"
---

# mq_receive(3) - Linux man page

## Name

mq_receive, mq_timedreceive - receive a message from a message queue

## Synopsis

```
#include <mqueue.h>

ssize_t mq_receive(mqd_t   mqdes  , char *  msg_ptr  ,
                   size_t   msg_len  , unsigned *  msg_prio  );

#include <time.h>
#include <mqueue.h>

ssize_t mq_timedreceive(mqd_t   mqdes  , char *  msg_ptr  ,
                   size_t   msg_len  , unsigned *  msg_prio  ,
                   const struct timespec *  abs_timeout  );
```

Link with *-lrt* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**mq_timedreceive** ():
: _XOPEN_SOURCE >= 600 || _POSIX_C_SOURCE >= 200112L

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEETbgYGT-twt23LKi_jCyWI&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSGXkJfcPH4EMxBEBFCufYSo2j-AcfIjwmhIzWmgkUemnl7Owt_Apmp42hkCbqOv13ixMFT2hbK-GKcq4_Mixxx00Y4Rw)

**mq_receive** () removes the oldest message with the highest priority from the message queue referred to by the descriptor *mqdes* , and places it in the buffer pointed to by *msg_ptr* . The *msg_len* argument specifies the size of the buffer pointed to by *msg_ptr* ; this must be greater than the *mq_msgsize* attribute of the queue (see **[mq_getattr](https://linux.die.net/man/3/mq_getattr)** (3)). If *msg_prio* is not NULL, then the buffer to which it points is used to return the priority associated with the received message.

If the queue is empty, then, by default, **mq_receive** () blocks until a message becomes available, or the call is interrupted by a signal handler. If the **O_NONBLOCK** flag is enabled for the message queue description, then the call instead fails immediately with the error **EAGAIN** .

**mq_timedreceive** () behaves just like **mq_receive** (), except that if the queue is empty and the **O_NONBLOCK** flag is not enabled for the message queue description, then *abs_timeout* points to a structure which specifies a ceiling on the time for which the call will block. This ceiling is an absolute timeout in seconds and nanoseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC), and it is specified in the following structure:

: 
  ```
  struct timespec {
      time_t tv_sec;        /* seconds */
      long   tv_nsec;       /* nanoseconds */
  };
  ```

If no message is available, and the timeout has already expired by the time of the call, **mq_timedreceive** () returns immediately.

## Return Value

On success, **mq_receive** () and **mq_timedreceive** () return the number of bytes in the received message; on error, -1 is returned, with *errno* set to indicate the error.

## Errors

**EAGAIN**

The queue was empty, and the **O_NONBLOCK** flag was set for the message queue description referred to by *mqdes* .

**EBADF**

The descriptor specified in *mqdes* was invalid.

**EINTR**

The call was interrupted by a signal handler; see **[signal](https://linux.die.net/man/7/signal)** (7).

**EINVAL**

The call would have blocked, and *abs_timeout* was invalid, either because *tv_sec* was less than zero, or because *tv_nsec* was less than zero or greater than 1000 million.
**EMSGSIZE**
: *msg_len* was less than the *mq_msgsize* attribute of the message queue.

**ETIMEDOUT**
: The call timed out before a message could be transferred.

## Conforming To

POSIX.1-2001.

## Notes

On Linux, **mq_timedreceive** () is a system call, and **mq_receive** () is a library function layered on top of that system call.

## See Also

**[mq_close](https://linux.die.net/man/3/mq_close)** (3), **[mq_getattr](https://linux.die.net/man/3/mq_getattr)** (3), **[mq_notify](https://linux.die.net/man/3/mq_notify)** (3), **[mq_open](https://linux.die.net/man/3/mq_open)** (3), **[mq_send](https://linux.die.net/man/3/mq_send)** (3), **[mq_unlink](https://linux.die.net/man/3/mq_unlink)** (3), **[mq_overview](https://linux.die.net/man/7/mq_overview)** (7), **[time](https://linux.die.net/man/7/time)** (7)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEETbgYGT-twt23LKi_jCyWI&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQX92ZuscUtRqWmBUansBjUeoMkZiLfxWoAdiZPcuiv6tBAnejy-SggLT9u2b-LccrzkZVdJ7MIfedOIFR9qCy5LeJ6lw)