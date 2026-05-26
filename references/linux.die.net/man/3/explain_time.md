---
title: "explain_time(3): explain time errors - Linux man pagetemu"
source: "https://linux.die.net/man/3/explain_time"
---

# explain_time(3) - Linux man page

## Name

explain_time - explain **[time](https://linux.die.net/man/2/time)** (2) errors

## Synopsis

#include <libexplain/time.h>  
const char *explain_time(time_t *t);  
const char *explain_errno_time(int errnum, time_t *t);  
void explain_message_time(char *message, int message_size, time_t *t);  
void explain_message_errno_time(char *message, int message_size, int errnum, time_t *t);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAvdxEEtRPmxk8OLdVOXt1o&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQjF6XtXy9Qj0kenbQ63fSb2xakfkfsIYHvSGy1yFq7OnlpNWHm1psq-FPh64rZRQjDTYftR2iwOwVm6bINtDCKInfzvA)

These functions may be used to obtain explanations for errors returned by the **[time](https://linux.die.net/man/2/time)** (2) system call.

**explain_time**

const char *explain_time(time_t *t);

The **explain_time** function is used to obtain an explanation of an error returned by the **[time](https://linux.die.net/man/2/time)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*t*

The original t, exactly as passed to the **[time](https://linux.die.net/man/2/time)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  time_t result = **time** (t);  
  if (result == (time_t)-1)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", **explain_time** (t));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_time_or_die](https://linux.die.net/man/3/explain_time_or_die)** (3) function.

**explain_errno_time**

const char *explain_errno_time(int errnum, time_t *t);

The **explain_errno_time** function is used to obtain an explanation of an error returned by the **[time](https://linux.die.net/man/2/time)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*t*

The original t, exactly as passed to the **[time](https://linux.die.net/man/2/time)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  time_t result = **time** (t);  
  if (result == (time_t)-1)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_time(err, t));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_time_or_die](https://linux.die.net/man/3/explain_time_or_die)** (3) function.

**explain_message_time**

void explain_message_time(char *message, int message_size, time_t *t);

The **explain_message_time** function is used to obtain an explanation of an error returned by the **[time](https://linux.die.net/man/2/time)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*t*

The original t, exactly as passed to the **[time](https://linux.die.net/man/2/time)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  time_t result = **time** (t);  
  if (result == (time_t)-1)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_time(message, sizeof(message), t);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_time_or_die](https://linux.die.net/man/3/explain_time_or_die)** (3) function.

**explain_message_errno_time**

void explain_message_errno_time(char *message, int message_size, int errnum, time_t *t);

The **explain_message_errno_time** function is used to obtain an explanation of an error returned by the **[time](https://linux.die.net/man/2/time)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*t*

The original t, exactly as passed to the **[time](https://linux.die.net/man/2/time)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  time_t result = **time** (t);  
  if (result == (time_t)-1)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_time(message, sizeof(message), err, t);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_time_or_die](https://linux.die.net/man/3/explain_time_or_die)** (3) function.

## See Also

**[time](https://linux.die.net/man/2/time)** (2)

get time in seconds
**[explain_time_or_die](https://linux.die.net/man/3/explain_time_or_die)** (3)
: get time in seconds and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)