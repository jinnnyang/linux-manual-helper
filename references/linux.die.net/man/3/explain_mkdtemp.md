---
title: "explain_mkdtemp(3): explain mkdtemp errors - Linux man pagetemu"
source: "https://linux.die.net/man/3/explain_mkdtemp"
---

# explain_mkdtemp(3) - Linux man page

## Name

explain_mkdtemp - explain **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) errors

## Synopsis

#include <libexplain/mkdtemp.h>  
const char *explain_mkdtemp(char *pathname);  
const char *explain_errno_mkdtemp(int errnum, char *pathname);  
void explain_message_mkdtemp(char *message, int message_size, char *pathname);  
void explain_message_errno_mkdtemp(char *message, int message_size, int errnum, char *pathname);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBm2MNUw73l-nkDDEoGXQzk&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQZPMz5UDI0HyraSmvtvZetQH_U_ge9NJuNeRP8Q0iJK1JfxkvMll0OPZ-0u9uToto2_9bQ2B-EaoKKSjod1bI-olN02g)

These functions may be used to obtain explanations for errors returned by the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call.

**explain_mkdtemp**

const char *explain_mkdtemp(char *pathname);

The **explain_mkdtemp** function is used to obtain an explanation of an error returned by the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*pathname*
: The original pathname, exactly as passed to the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call.

Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  char *result = mkdtemp(pathname);  
  if (!result)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_mkdtemp(pathname));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_mkdtemp_or_die](https://linux.die.net/man/3/explain_mkdtemp_or_die)** (3) function.

**explain_errno_mkdtemp**

const char *explain_errno_mkdtemp(int errnum, char *pathname);

The **explain_errno_mkdtemp** function is used to obtain an explanation of an error returned by the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*pathname*
: The original pathname, exactly as passed to the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call.

Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  char *result = mkdtemp(pathname);  
  if (!result)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_mkdtemp(err, pathname));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_mkdtemp_or_die](https://linux.die.net/man/3/explain_mkdtemp_or_die)** (3) function.

**explain_message_mkdtemp**

void explain_message_mkdtemp(char *message, int message_size, char *pathname);

The **explain_message_mkdtemp** function is used to obtain an explanation of an error returned by the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*pathname*
: The original pathname, exactly as passed to the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  char *result = mkdtemp(pathname);  
  if (!result)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_mkdtemp(message, sizeof(message), pathname);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_mkdtemp_or_die](https://linux.die.net/man/3/explain_mkdtemp_or_die)** (3) function.

**explain_message_errno_mkdtemp**

void explain_message_errno_mkdtemp(char *message, int message_size, int errnum, char *pathname);

The **explain_message_errno_mkdtemp** function is used to obtain an explanation of an error returned by the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*pathname*
: The original pathname, exactly as passed to the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  char *result = mkdtemp(pathname);  
  if (!result)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_mkdtemp(message, sizeof(message), err, pathname);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_mkdtemp_or_die](https://linux.die.net/man/3/explain_mkdtemp_or_die)** (3) function.

## See Also

**[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3)

: create a unique temporary directory

**[explain_mkdtemp_or_die](https://linux.die.net/man/3/explain_mkdtemp_or_die)** (3)
: create a unique temporary directory and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)