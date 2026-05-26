---
title: "explain_mknod(3): explain mknod errors - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/explain_mknod"
---

# explain_mknod(3) - Linux man page

## Name

explain_mknod - explain **[mknod](https://linux.die.net/man/2/mknod)** (2) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBm2MNUw73l-nkDDEoGXQzk&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSC-cGN8FEWh9pZBapgd83rRngwd1J_imOaBzFtCcFukirWaohulUdTpfcE2k4FphtvNsleGIYWu9TG29oFyzfUGtryDg)

#include <libexplain/mknod.h>  
const char *explain_mknod(const char *pathname, mode_t mode, dev_t dev);  
const char *explain_errno_mknod(int errnum, const char *pathname, mode_t mode, dev_t dev);  
void explain_message_mknod(char *message, int message_size, const char *pathname, mode_t mode, dev_t dev);  
void explain_message_errno_mknod(char *message, int message_size, int errnum, const char *pathname, mode_t mode, dev_t dev);

## Description

These functions may be used to obtain explanations for errors returned by the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

**explain_mknod**

const char *explain_mknod(const char *pathname, mode_t mode, dev_t dev);

The **explain_mknod** function is used to obtain an explanation of an error returned by the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*pathname*
: The original pathname, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*mode*

The original mode, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*dev*

The original dev, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (mknod(pathname, mode, dev) < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_mknod(pathname, mode, dev));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_mknod_or_die](https://linux.die.net/man/3/explain_mknod_or_die)** (3) function.

**explain_errno_mknod**

const char *explain_errno_mknod(int errnum, const char *pathname, mode_t mode, dev_t dev);

The **explain_errno_mknod** function is used to obtain an explanation of an error returned by the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*pathname*
: The original pathname, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*mode*

The original mode, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*dev*

The original dev, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (mknod(pathname, mode, dev) < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_mknod(err, pathname, mode, dev));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_mknod_or_die](https://linux.die.net/man/3/explain_mknod_or_die)** (3) function.

**explain_message_mknod**

void explain_message_mknod(char *message, int message_size, const char *pathname, mode_t mode, dev_t dev);

The **explain_message_mknod** function is used to obtain an explanation of an error returned by the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*pathname*
: The original pathname, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*mode*

The original mode, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*dev*

The original dev, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (mknod(pathname, mode, dev) < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_mknod(message, sizeof(message), pathname, mode, dev);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_mknod_or_die](https://linux.die.net/man/3/explain_mknod_or_die)** (3) function.

**explain_message_errno_mknod**

void explain_message_errno_mknod(char *message, int message_size, int errnum, const char *pathname, mode_t mode, dev_t dev);

The **explain_message_errno_mknod** function is used to obtain an explanation of an error returned by the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*pathname*
: The original pathname, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*mode*

The original mode, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*dev*

The original dev, exactly as passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (mknod(pathname, mode, dev) < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_mknod(message, sizeof(message), err, pathname, mode, dev);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_mknod_or_die](https://linux.die.net/man/3/explain_mknod_or_die)** (3) function.

## See Also

**[mknod](https://linux.die.net/man/2/mknod)** (2)

: create a special or ordinary file

**[explain_mknod_or_die](https://linux.die.net/man/3/explain_mknod_or_die)** (3)
: create a special or ordinary file and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBm2MNUw73l-nkDDEoGXQzk&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR7GsVljxD_2h98xSz2eKVicpEQcSJ1oCNlURgIa8wQIjy15XfSzaQ5Wlundb1o2zHeMTpT2TCnPZXH5bH-R-1J_1Zt9g)