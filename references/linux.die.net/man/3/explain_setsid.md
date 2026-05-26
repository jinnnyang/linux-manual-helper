---
title: "explain_setsid(3): explain setsid errors - Linux man page"
source: "https://linux.die.net/man/3/explain_setsid"
---

# explain_setsid(3) - Linux man page

## Name

explain_setsid - explain **[setsid](https://linux.die.net/man/2/setsid)** (2) errors

## Synopsis

#include <libexplain/setsid.h>  
const char *explain_setsid(void);  
const char *explain_errno_setsid(int errnum, void);  
void explain_message_setsid(char *message, int message_size, void);  
void explain_message_errno_setsid(char *message, int message_size, int errnum, void);

## Description

These functions may be used to obtain explanations for errors returned by the **[setsid](https://linux.die.net/man/2/setsid)** (2) system call.

**explain_setsid**

const char *explain_setsid(void);

The **explain_setsid** function is used to obtain an explanation of an error returned by the **[setsid](https://linux.die.net/man/2/setsid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = setsid();  
  if (result < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_setsid());
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setsid_or_die](https://linux.die.net/man/3/explain_setsid_or_die)** (3) function.

**explain_errno_setsid**

const char *explain_errno_setsid(int errnum, void);

The **explain_errno_setsid** function is used to obtain an explanation of an error returned by the **[setsid](https://linux.die.net/man/2/setsid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = setsid();  
  if (result < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_setsid(err, ));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setsid_or_die](https://linux.die.net/man/3/explain_setsid_or_die)** (3) function.

**explain_message_setsid**

void explain_message_setsid(char *message, int message_size, void);

The **explain_message_setsid** function is used to obtain an explanation of an error returned by the **[setsid](https://linux.die.net/man/2/setsid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = setsid();  
  if (result < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_setsid(message, sizeof(message), );
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setsid_or_die](https://linux.die.net/man/3/explain_setsid_or_die)** (3) function.

**explain_message_errno_setsid**

void explain_message_errno_setsid(char *message, int message_size, int errnum, void);

The **explain_message_errno_setsid** function is used to obtain an explanation of an error returned by the **[setsid](https://linux.die.net/man/2/setsid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = setsid();  
  if (result < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_setsid(message, sizeof(message), err, );
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_setsid_or_die](https://linux.die.net/man/3/explain_setsid_or_die)** (3) function.

## See Also

**[setsid](https://linux.die.net/man/2/setsid)** (2)

: creates a session and sets the process group ID

**[explain_setsid_or_die](https://linux.die.net/man/3/explain_setsid_or_die)** (3)
: creates a session and sets the process group ID and report errors

## Copyright

libexplain version 0.52  
Copyright © 2011 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)