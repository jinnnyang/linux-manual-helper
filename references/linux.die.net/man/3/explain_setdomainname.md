---
title: explain_setdomainname(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/explain_setdomainname"
---

# explain_setdomainname(3) - Linux man page

## Name

explain_setdomainname - explain **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDxW7ta0bPRsB4QK8n2Al9M&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/674dcf1a-f80a-49e5-a90d-8aa50b1e22fb.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRn-6sv7_lfNEmCntnhnGBTAS5wDGEIYK3KN9CBrMxb2-r2EXmzc4G_zHzsUWbLGz9z5ad2HvP7oiuMu4855G1zSpOzTg)

#include <libexplain/setdomainname.h>  
const char *explain_setdomainname(const char *data, size_t data_size);  
const char *explain_errno_setdomainname(int errnum, const char *data, size_t data_size);  
void explain_message_setdomainname(char *message, int message_size, const char *data, size_t data_size);  
void explain_message_errno_setdomainname(char *message, int message_size, int errnum, const char *data, size_t data_size);

## Description

These functions may be used to obtain explanations for errors returned by the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.

**explain_setdomainname**

const char *explain_setdomainname(const char *data, size_t data_size);

The **explain_setdomainname** function is used to obtain an explanation of an error returned by the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*data*

The original data, exactly as passed to the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.
*data_size*
: The original data_size, exactly as passed to the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.

Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (setdomainname(data, data_size) < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_setdomainname(data, data_size));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setdomainname_or_die](https://linux.die.net/man/3/explain_setdomainname_or_die)** (3) function.

**explain_errno_setdomainname**

const char *explain_errno_setdomainname(int errnum, const char *data, size_t data_size);

The **explain_errno_setdomainname** function is used to obtain an explanation of an error returned by the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*data*

The original data, exactly as passed to the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.
*data_size*
: The original data_size, exactly as passed to the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.

Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (setdomainname(data, data_size) < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_setdomainname(err, data, data_size));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setdomainname_or_die](https://linux.die.net/man/3/explain_setdomainname_or_die)** (3) function.

**explain_message_setdomainname**

void explain_message_setdomainname(char *message, int message_size, const char *data, size_t data_size);

The **explain_message_setdomainname** function is used to obtain an explanation of an error returned by the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*data*

The original data, exactly as passed to the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.
*data_size*
: The original data_size, exactly as passed to the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (setdomainname(data, data_size) < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_setdomainname(message, sizeof(message), data, data_size);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setdomainname_or_die](https://linux.die.net/man/3/explain_setdomainname_or_die)** (3) function.

**explain_message_errno_setdomainname**

void explain_message_errno_setdomainname(char *message, int message_size, int errnum, const char *data, size_t data_size);

The **explain_message_errno_setdomainname** function is used to obtain an explanation of an error returned by the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*data*

The original data, exactly as passed to the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.
*data_size*
: The original data_size, exactly as passed to the **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (setdomainname(data, data_size) < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_setdomainname(message, sizeof(message), err, data, data_size);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setdomainname_or_die](https://linux.die.net/man/3/explain_setdomainname_or_die)** (3) function.

## See Also

**[setdomainname](https://linux.die.net/man/2/setdomainname)** (2)

: set domain name

**[explain_setdomainname_or_die](https://linux.die.net/man/3/explain_setdomainname_or_die)** (3)
: set domain name and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)