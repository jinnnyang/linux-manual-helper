---
title: explain_gethostname(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_gethostname"
---

# explain_gethostname(3) - Linux man page

## Name

explain_gethostname - explain **[gethostname](https://linux.die.net/man/2/gethostname)** (2) errors

## Synopsis

#include <libexplain/gethostname.h>  
const char *explain_gethostname(char *data, size_t data_size);  
const char *explain_errno_gethostname(int errnum, char *data, size_t data_size);  
void explain_message_gethostname(char *message, int message_size, char *data, size_t data_size);  
void explain_message_errno_gethostname(char *message, int message_size, int errnum, char *data, size_t data_size);

## Description

These functions may be used to obtain explanations for errors returned by the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.

**explain_gethostname**

const char *explain_gethostname(char *data, size_t data_size);

The **explain_gethostname** function is used to obtain an explanation of an error returned by the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (gethostname(data, data_size) < 0)
  {
      fprintf(stderr, "%s\n", explain_gethostname(data, data_size));
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_gethostname_or_die](https://linux.die.net/man/3/explain_gethostname_or_die)** (3) function.
*data*

The original data, exactly as passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.
*data_size*
: The original data_size, exactly as passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.

Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**explain_errno_gethostname**

const char *explain_errno_gethostname(int errnum, char *data, size_t data_size);

The **explain_errno_gethostname** function is used to obtain an explanation of an error returned by the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (gethostname(data, data_size) < 0)
  {
      int err = errno;
      fprintf(stderr, "%s\n", explain_errno_gethostname(err, data, data_size));
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_gethostname_or_die](https://linux.die.net/man/3/explain_gethostname_or_die)** (3) function.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*data*

The original data, exactly as passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.
*data_size*
: The original data_size, exactly as passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.

Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**explain_message_gethostname**

void explain_message_gethostname(char *message, int message_size, char *data, size_t data_size);

The **explain_message_gethostname** function is used to obtain an explanation of an error returned by the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (gethostname(data, data_size) < 0)
  {
      char message[3000];
      explain_message_gethostname(message, sizeof(message), data, data_size);
      fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_gethostname_or_die](https://linux.die.net/man/3/explain_gethostname_or_die)** (3) function.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*data*

The original data, exactly as passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.
*data_size*
: The original data_size, exactly as passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.

**explain_message_errno_gethostname**

void explain_message_errno_gethostname(char *message, int message_size, int errnum, char *data, size_t data_size);

The **explain_message_errno_gethostname** function is used to obtain an explanation of an error returned by the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (gethostname(data, data_size) < 0)
  {
      int err = errno;
      char message[3000];
      explain_message_errno_gethostname(message, sizeof(message), err, data,
          data_size);
      fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_gethostname_or_die](https://linux.die.net/man/3/explain_gethostname_or_die)** (3) function.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*data*

The original data, exactly as passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.
*data_size*
: The original data_size, exactly as passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.

## See Also

**[gethostname](https://linux.die.net/man/2/gethostname)** (2)

: get/set hostname

**[explain_gethostname_or_die](https://linux.die.net/man/3/explain_gethostname_or_die)** (3)
: get/set hostname and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENUnulPQNuEieEQMNnj9ejY&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQXzK362YyB_ZpXBaMXMPKAJx9dycSx0aJMEMhxD3vZ4AE0RlFUrsGoVK-4tqnoU7rq6L0-9h3NkROccMBY-3Z0r2tJ6Q)