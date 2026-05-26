---
title: "explain_stime(3): explain stime errors - Linux man page"
source: "https://linux.die.net/man/3/explain_stime"
---

# explain_stime(3) - Linux man page

## Name

explain_stime - explain **[stime](https://linux.die.net/man/2/stime)** (2) errors

## Synopsis

#include <libexplain/stime.h>  
const char *explain_stime(time_t *t);  
const char *explain_errno_stime(int errnum, time_t *t);  
void explain_message_stime(char *message, int message_size, time_t *t);  
void explain_message_errno_stime(char *message, int message_size, int errnum, time_t *t);

## Description

These functions may be used to obtain explanations for errors returned by the **[stime](https://linux.die.net/man/2/stime)** (2) system call.

**explain_stime**

const char *explain_stime(time_t *t);

The **explain_stime** function is used to obtain an explanation of an error returned by the **[stime](https://linux.die.net/man/2/stime)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*t*

The original t, exactly as passed to the **[stime](https://linux.die.net/man/2/stime)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if ( **stime** (t) < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", **explain_stime** (t));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_stime_or_die](https://linux.die.net/man/3/explain_stime_or_die)** (3) function.

**explain_errno_stime**

const char *explain_errno_stime(int errnum, time_t *t);

The **explain_errno_stime** function is used to obtain an explanation of an error returned by the **[stime](https://linux.die.net/man/2/stime)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*t*

The original t, exactly as passed to the **[stime](https://linux.die.net/man/2/stime)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if ( **stime** (t) < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_stime(err, t));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_stime_or_die](https://linux.die.net/man/3/explain_stime_or_die)** (3) function.

**explain_message_stime**

void explain_message_stime(char *message, int message_size, time_t *t);

The **explain_message_stime** function is used to obtain an explanation of an error returned by the **[stime](https://linux.die.net/man/2/stime)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*t*

The original t, exactly as passed to the **[stime](https://linux.die.net/man/2/stime)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if ( **stime** (t) < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_stime(message, sizeof(message), t);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_stime_or_die](https://linux.die.net/man/3/explain_stime_or_die)** (3) function.

**explain_message_errno_stime**

void explain_message_errno_stime(char *message, int message_size, int errnum, time_t *t);

The **explain_message_errno_stime** function is used to obtain an explanation of an error returned by the **[stime](https://linux.die.net/man/2/stime)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*t*

The original t, exactly as passed to the **[stime](https://linux.die.net/man/2/stime)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if ( **stime** (t) < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_stime(message, sizeof(message), err, t);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_stime_or_die](https://linux.die.net/man/3/explain_stime_or_die)** (3) function.

## See Also

**[stime](https://linux.die.net/man/2/stime)** (2)

: set system time

**[explain_stime_or_die](https://linux.die.net/man/3/explain_stime_or_die)** (3)
: set system time and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)