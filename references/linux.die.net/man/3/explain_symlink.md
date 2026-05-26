---
title: "explain_symlink(3): explain symlink errors - Linux man pagetemu"
source: "https://linux.die.net/man/3/explain_symlink"
---

# explain_symlink(3) - Linux man page

## Name

explain_symlink - explain **[symlink](https://linux.die.net/man/2/symlink)** (2) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFr78PgwVHQOz1k6nt42FPw&pixel=true) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/thumbnail/s/c0d4c6286a90437e201a09a21207eaee_d970348955a7.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ3SZ6PMnx5f2VScJlYnmXoNSE9NBN2cOmHDzDCVapWvpvdFgh7wbyuw295qMYCnqEvvy2pI54i3G60DFWj2OYXZzaBKw)

#include <libexplain/symlink.h>  
const char *explain_symlink(const char *oldpath, const char *newpath);  
const char *explain_errno_symlink(int errnum, const char *oldpath, const char *newpath);  
void explain_message_symlink(char *message, int message_size, const char *oldpath, const char *newpath);  
void explain_message_errno_symlink(char *message, int message_size, int errnum, const char *oldpath, const char *newpath);

## Description

These functions may be used to obtain explanations for **[symlink](https://linux.die.net/man/2/symlink)** (2) errors.

**explain_symlink**

const char *explain_symlink(const char *oldpath, const char *newpath);

The explain_symlink function is used to obtain an explanation of an error returned by the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (symlink(oldpath, rewpath) < 0)
  {
      fprintf(stderr, '%s0, explain_symlink(oldpath, newpath));
      exit(EXIT_FAILURE);
  }
  ```

*oldpath*

The original oldpath, exactly as passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.

*newpath*

The original newpath, exactly as passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**explain_errno_symlink**

const char *explain_errno_symlink(int errnum, const char *oldpath, const char * newpath);

The explain_errno_symlink function is used to obtain an explanation of an error returned by the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (symlink(oldpath, newpath) < 0)
  {
      int err = errno;
      fprintf(stderr, '%s0, explain_errno_symlink(err, oldpath,
          newpath));
      exit(EXIT_FAILURE);
  }
  ```

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*oldpath*

The original oldpath, exactly as passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.

*newpath*

The original newpath, exactly as passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**explain_message_symlink**

void explain_message_symlink(char *message, int message_size, const char *oldpath, const char *newpath);

The explain_message_symlink function is used to obtain an explanation of an error returned by the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno]fP global variable will be used to obtain the error value to be decoded.*

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (symlink(oldpath, newpath) < 0)
  {
      char message[3000];
      explain_message_symlink(message, sizeof(message), oldpath,
          newpath);
      fprintf(stderr, '%s0, message);
      exit(EXIT_FAILURE);
  }
  ```

*message*

The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*oldpath*

The original oldpath, exactly as passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.

*newpath*

The original newpath, exactly as passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.

**explain_message_errno_symlink**

void explain_message_errno_symlink(char *message, int message_size, int errnum, const char *oldpath, const char *newpath);

The explain_message_errno_symlink function is used to obtain an explanation of an error returned by the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.

This function is intended to be used in a fashion similar to the following example:

```
if (symlink(oldpath, newpath) < 0)
{
    int err = errno;
    char message[3000];
    explain_message_errno_symlink(message, sizeof(message), err,
        oldpath, newpath);
    fprintf(stderr, '%s0, message);
    exit(EXIT_FAILURE);
}
```
*message*

The location in which to store the returned message. Because a message return buffer has been supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*oldpath*

The original oldpath, exactly as passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.

*newpath*

The original newpath, exactly as passed to the **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Author

Written by Peter Miller <[pmiller@opensource.org.au](mailto:pmiller@opensource.org.au)>

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3), **[explain_symlink_or_die](https://linux.die.net/man/3/explain_symlink_or_die)** (3)