---
title: "explain_vsprintf(3): explain vsprintf errors - Linux man pagetemu"
source: "https://linux.die.net/man/3/explain_vsprintf"
---

# explain_vsprintf(3) - Linux man page

## Name

explain_vsprintf - explain **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELO58n0ODBMJzPEU5KcIi08&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTv5IWTMa6NukVBuTeqHKEwGfXTvjx9aOaIngguit5zfRPcL3RlIHg0hFuMZO3ul4bsYtYvZUkZMmqhu41SkRGK-kYuEA)

#include <libexplain/vsprintf.h>  
const char *explain_vsprintf(char *data, const char *format, va_list ap);  
const char *explain_errno_vsprintf(int errnum, char *data, const char *format, va_list ap);  
void explain_message_vsprintf(char *message, int message_size, char *data, const char *format, va_list ap);  
void explain_message_errno_vsprintf(char *message, int message_size, int errnum, char *data, const char *format, va_list ap);

## Description

These functions may be used to obtain explanations for errors returned by the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

**explain_vsprintf**

const char *explain_vsprintf(char *data, const char *format, va_list ap);

The **explain_vsprintf** function is used to obtain an explanation of an error returned by the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*data*

The original data, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*format*

The original format, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*ap*

The original ap, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  errno = 0;  
  int result = vsprintf(data, format, ap);  
  if (result < 0 && errno != 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_vsprintf(data, format, ap));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_vsprintf_or_die](https://linux.die.net/man/3/explain_vsprintf_or_die)** (3) function.

**explain_errno_vsprintf**

const char *explain_errno_vsprintf(int errnum, char *data, const char *format, va_list ap);

The **explain_errno_vsprintf** function is used to obtain an explanation of an error returned by the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*data*

The original data, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*format*

The original format, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*ap*

The original ap, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  errno = 0;  
  int result = vsprintf(data, format, ap);  
  if (result < 0 && errno != 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_vsprintf(err, data, format, ap));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_vsprintf_or_die](https://linux.die.net/man/3/explain_vsprintf_or_die)** (3) function.

**explain_message_vsprintf**

void explain_message_vsprintf(char *message, int message_size, char *data, const char *format, va_list ap);

The **explain_message_vsprintf** function is used to obtain an explanation of an error returned by the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*data*

The original data, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*format*

The original format, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*ap*

The original ap, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  errno = 0;  
  int result = vsprintf(data, format, ap);  
  if (result < 0 && errno != 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_vsprintf(message, sizeof(message), data, format, ap);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_vsprintf_or_die](https://linux.die.net/man/3/explain_vsprintf_or_die)** (3) function.

**explain_message_errno_vsprintf**

void explain_message_errno_vsprintf(char *message, int message_size, int errnum, char *data, const char *format, va_list ap);

The **explain_message_errno_vsprintf** function is used to obtain an explanation of an error returned by the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*data*

The original data, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*format*

The original format, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.

*ap*

The original ap, exactly as passed to the **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  errno = 0;  
  int result = vsprintf(data, format, ap);  
  if (result < 0 && errno != 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_vsprintf(message, sizeof(message), err, data, format, ap);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_vsprintf_or_die](https://linux.die.net/man/3/explain_vsprintf_or_die)** (3) function.

## See Also

**[vsprintf](https://linux.die.net/man/3/vsprintf)** (3)

: formatted output conversion

**[explain_vsprintf_or_die](https://linux.die.net/man/3/explain_vsprintf_or_die)** (3)
: formatted output conversion and report errors

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)