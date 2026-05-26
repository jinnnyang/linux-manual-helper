---
title: "explain_tcflush(3): explain tcflush errors - Linux man pagetemu"
source: "https://linux.die.net/man/3/explain_tcflush"
---

# explain_tcflush(3) - Linux man page

## Name

explain_tcflush - explain **[tcflush](https://linux.die.net/man/3/tcflush)** (3) errors

## Synopsis

#include <libexplain/tcflush.h>  
const char *explain_tcflush(int fildes, int selector);  
const char *explain_errno_tcflush(int errnum, int fildes, int selector);  
void explain_message_tcflush(char *message, int message_size, int fildes, int selector);  
void explain_message_errno_tcflush(char *message, int message_size, int errnum, int fildes, int selector);

## Description

These functions may be used to obtain explanations for errors returned by the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.

**explain_tcflush**

const char *explain_tcflush(int fildes, int selector);

The **explain_tcflush** function is used to obtain an explanation of an error returned by the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*fildes*

The original fildes, exactly as passed to the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.
*selector*
: The original selector, exactly as passed to the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.

Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (tcflush(fildes, selector) < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_tcflush(fildes, selector));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_tcflush_or_die](https://linux.die.net/man/3/explain_tcflush_or_die)** (3) function.

**explain_errno_tcflush**

const char *explain_errno_tcflush(int errnum, int fildes, int selector);

The **explain_errno_tcflush** function is used to obtain an explanation of an error returned by the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*fildes*

The original fildes, exactly as passed to the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.
*selector*
: The original selector, exactly as passed to the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.

Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (tcflush(fildes, selector) < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_tcflush(err, fildes, selector));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_tcflush_or_die](https://linux.die.net/man/3/explain_tcflush_or_die)** (3) function.

**explain_message_tcflush**

void explain_message_tcflush(char *message, int message_size, int fildes, int selector);

The **explain_message_tcflush** function is used to obtain an explanation of an error returned by the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*fildes*

The original fildes, exactly as passed to the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.
*selector*
: The original selector, exactly as passed to the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (tcflush(fildes, selector) < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_tcflush(message, sizeof(message), fildes, selector);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_tcflush_or_die](https://linux.die.net/man/3/explain_tcflush_or_die)** (3) function.

**explain_message_errno_tcflush**

void explain_message_errno_tcflush(char *message, int message_size, int errnum, int fildes, int selector);

The **explain_message_errno_tcflush** function is used to obtain an explanation of an error returned by the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*fildes*

The original fildes, exactly as passed to the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.
*selector*
: The original selector, exactly as passed to the **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (tcflush(fildes, selector) < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_tcflush(message, sizeof(message), err, fildes, selector);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_tcflush_or_die](https://linux.die.net/man/3/explain_tcflush_or_die)** (3) function.

## See Also

**[tcflush](https://linux.die.net/man/3/tcflush)** (3)

: discard terminal data

**[explain_tcflush_or_die](https://linux.die.net/man/3/explain_tcflush_or_die)** (3)
: discard terminal data and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIMeIAd8CaIhtUy_3AahCE0&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT-5_z6xXYaEGO5nwrriii5g-Uv7wJzhZvW_vVEAnubCQhZNXmMOqkoWmo2kki917tLJgz-rwcLf9bvhQJPTYn0cojgCQ)