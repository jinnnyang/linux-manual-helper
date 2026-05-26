---
title: "explain_setgroups(3): explain setgroups errors - Linux man pageTemu"
source: "https://linux.die.net/man/3/explain_setgroups"
---

# explain_setgroups(3) - Linux man page

## Name

explain_setgroups - explain **[setgroups](https://linux.die.net/man/2/setgroups)** (2) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDxW7ta0bPRsB4QK8n2Al9M&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/674dcf1a-f80a-49e5-a90d-8aa50b1e22fb.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTTUS3zBrqe242VomNt-hHiTrPJ2HGhB2pf0NMCjvgj961h6hxGDhrUlD7ZwEAa526HozCeo1xQ7z1Y3YcSIOJIe7UViQ)

#include <libexplain/setgroups.h>  
const char *explain_setgroups(size_t data_size, const gid_t *data);  
const char *explain_errno_setgroups(int errnum, size_t data_size, const gid_t *data);  
void explain_message_setgroups(char *message, int message_size, size_t data_size, const gid_t *data);  
void explain_message_errno_setgroups(char *message, int message_size, int errnum, size_t data_size, const gid_t *data);

## Description

These functions may be used to obtain explanations for errors returned by the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

**explain_setgroups**

const char *explain_setgroups(size_t data_size, const gid_t *data);

The **explain_setgroups** function is used to obtain an explanation of an error returned by the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*data_size*
: The original data_size, exactly as passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

*data*

The original data, exactly as passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (setgroups(data_size, data) < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_setgroups(data_size, data));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setgroups_or_die](https://linux.die.net/man/3/explain_setgroups_or_die)** (3) function.

**explain_errno_setgroups**

const char *explain_errno_setgroups(int errnum, size_t data_size, const gid_t *data);

The **explain_errno_setgroups** function is used to obtain an explanation of an error returned by the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*data_size*
: The original data_size, exactly as passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

*data*

The original data, exactly as passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (setgroups(data_size, data) < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_setgroups(err, data_size, data));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setgroups_or_die](https://linux.die.net/man/3/explain_setgroups_or_die)** (3) function.

**explain_message_setgroups**

void explain_message_setgroups(char *message, int message_size, size_t data_size, const gid_t *data);

The **explain_message_setgroups** function is used to obtain an explanation of an error returned by the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*data_size*
: The original data_size, exactly as passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

*data*

The original data, exactly as passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (setgroups(data_size, data) < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_setgroups(message, sizeof(message), data_size, data);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setgroups_or_die](https://linux.die.net/man/3/explain_setgroups_or_die)** (3) function.

**explain_message_errno_setgroups**

void explain_message_errno_setgroups(char *message, int message_size, int errnum, size_t data_size, const gid_t *data);

The **explain_message_errno_setgroups** function is used to obtain an explanation of an error returned by the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*data_size*
: The original data_size, exactly as passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

*data*

The original data, exactly as passed to the **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (setgroups(data_size, data) < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_setgroups(message, sizeof(message), err, data_size, data);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setgroups_or_die](https://linux.die.net/man/3/explain_setgroups_or_die)** (3) function.

## See Also

**[setgroups](https://linux.die.net/man/2/setgroups)** (2)

: get/set list of supplementary group IDs

**[explain_setgroups_or_die](https://linux.die.net/man/3/explain_setgroups_or_die)** (3)
: get/set list of supplementary group IDs and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)