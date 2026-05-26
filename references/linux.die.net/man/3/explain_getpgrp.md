---
title: "explain_getpgrp(3): explain getpgrp errors - Linux man page"
source: "https://linux.die.net/man/3/explain_getpgrp"
---

# explain_getpgrp(3) - Linux man page

## Name

explain_getpgrp - explain **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) errors

## Synopsis

#include <libexplain/getpgrp.h>  
const char *explain_getpgrp(pid_t pid);  
const char *explain_errno_getpgrp(int errnum, pid_t pid);  
void explain_message_getpgrp(char *message, int message_size, pid_t pid);  
void explain_message_errno_getpgrp(char *message, int message_size, int errnum, pid_t pid);

## Description

These functions may be used to obtain explanations for errors returned by the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call.

**Note:** the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) function has two implementations. The POSIX.1 version has no arguments, while the BSD version has one argument. For simplicity of implementation, the argument list seen here includes the *pid* argument.

The POSIX.1 getpgid() semantics can be obtained by calling **getpgrp** (0) on BSD systems, and this is the API for libexplain, even on systems that do not use the BSD API.

**explain_getpgrp**

const char *explain_getpgrp(pid_t pid);

The **explain_getpgrp** function is used to obtain an explanation of an error returned by the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*pid*

The original pid, exactly as passed to the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = getpgrp(pid);  
  if (result < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_getpgrp(pid));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getpgrp_or_die](https://linux.die.net/man/3/explain_getpgrp_or_die)** (3) function.

**explain_errno_getpgrp**

const char *explain_errno_getpgrp(int errnum, pid_t pid);

The **explain_errno_getpgrp** function is used to obtain an explanation of an error returned by the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*pid*

The original pid, exactly as passed to the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = getpgrp(pid);  
  if (result < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_getpgrp(err, pid));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getpgrp_or_die](https://linux.die.net/man/3/explain_getpgrp_or_die)** (3) function.

**explain_message_getpgrp**

void explain_message_getpgrp(char *message, int message_size, pid_t pid);

The **explain_message_getpgrp** function is used to obtain an explanation of an error returned by the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*pid*

The original pid, exactly as passed to the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = getpgrp(pid);  
  if (result < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_getpgrp(message, sizeof(message), pid);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getpgrp_or_die](https://linux.die.net/man/3/explain_getpgrp_or_die)** (3) function.

**explain_message_errno_getpgrp**

void explain_message_errno_getpgrp(char *message, int message_size, int errnum, pid_t pid);

The **explain_message_errno_getpgrp** function is used to obtain an explanation of an error returned by the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*pid*

The original pid, exactly as passed to the **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = getpgrp(pid);  
  if (result < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_getpgrp(message, sizeof(message), err, pid);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getpgrp_or_die](https://linux.die.net/man/3/explain_getpgrp_or_die)** (3) function.

## See Also

**[getpgrp](https://linux.die.net/man/2/getpgrp)** (2)

: get process group

**[explain_getpgrp_or_die](https://linux.die.net/man/3/explain_getpgrp_or_die)** (3)
: get process group and report errors

## Copyright

libexplain version 0.52  
Copyright © 2011 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV0t7bIDllFgarwikQn0XGdD80gUM6Ewr4PCdhSSDjZo3uZ0kHS-36q1CImm2WA43S74AcgR6IbgA86ykmIlEn35lP6vLFIHfqZFF_x_ESkxboMxgjZMa4J8PB4xMlfDRTboEr_4q-bkY-OwvaWvQGeOR7EMcqUbU8e1poeZ63CRqKRZEZpgjfxNXtOZLJLKSYniRLc_4etkZDRQp9ZY5x2Pzs7jABuoYP0sW9Glak1OUm88p-0isYY_uX8nn_4BCD3umPb611-DdPRMh80jl1eGCzaVv8WgPvvtwYChy1mMTDpWrmA2Ug5UpZOm4QHPLRrYo6sDV3sVaA_APuLGrIPS1TU2uCvfrL9gqbmb5xIlOqdiSBXaIeRoL80YxPmi9OnbpLNU3XA5O6PQ-AaniBmBq-UE-Kba-WLme1m6P7iyiC50pv3x_mBFpkn9usa6s1UDOOfwtS9cEEiwkyJ8e8Nt9QQok-sw7P1pDU7wZh87AagnznBT7DGdt7_K9jQuoSHh5RedtxEb37bOdVewsVHO2kB8WJmFSlOl4LxKX2w9ReueqHr4Pf6OkhebHSBQMWf5QsA8OKDY26yUb8nAIw7dzzbx7YNN8bLDzaylFVMkh_E-Oh2mRFnBaIVmRiww99bIgaW30Sn_ipr3b1NlTUEXYWQnoKPvizHXHc5kaP6gkR1f4cnYv7B6J58boMMmWf1JaBRSm8MbFHCaQr0fbN52xAeboS67aT5MlU_kvosF5-sjdO9IMIH5Qakaw58dEQYsnXsKndATSd07vQ_dgjqnA8o6Z3LOpRzwQI1K7uCLamTmDjgs7ZhKlZiuUz-U1gb2VAqXvqm2ETPBXC7sHl-y7OfLfs5SMerDyq1bm-bgbhlhqHX8LFcofObG9InCZ5jQHH45ent6J7-yYSLm9Sybed2D_rrygXaHSPnbwliUGKfM01VKU4WTnU1dhh-UpoH5kTVOag01imwM1Ij59ErPxxWszSigq7sfKtkFX4I10PjalTq2el5_q9LdUpVrYJhn8WGgD4SWcaNqYDuKYUGa64et3VdtzuTCg0U_Q_rwVCFMiEG4xbiffw2xWsdirH7LDA4iFvDN3BiAgRbOIXKIVMtlnBr3XNzsNES2WEA4FPJ_BI6CXFihTWqF_NRYCG-CxLp57x3sznlqd_w8hZQCAVdFjNsCnM_ATA4TFasAn6limeFNtrHWFW_mhm75JdOl45TNXxea657NZib8zdkZKVNloqzSwBo26xfWQa785EWrEXD1GHDOfweDL-D8z5SKd0A1zQUeC2V8-5F1fezxzM8qULCI4zFmJTjemJLImjLzuwBCWUnR2Jh_FJzeaua4ijurmL3ZczU2Bj8Bp6XZ17jCnP3tgJv2h8zQr0Aucp12Hxm6ef7ZhwWHwHJwP4lhcxqyV81RpkZZA5i-r7NdTNExYMSwR_wg4StKpC2SiRR-bn_nwUZ91qVaaLRx_qXMGFuzvPunA5i1ow-H-2JXVy2-Wi2hJBwgpRc23yaJeRo0rYS_Ef8ariXeSa233GB6BEgSe7ifM5C3BYCWxR9jVFDKVyyNUsvDRc2tSr1yh_hKodfYwgoRW4bS5XT63ClSu-Aagq7ADE89N8KinLXZgMmBgxhUJPmsPTn7_-mBnd2k5ukzAq36WI7UlSWSLRKyIpz4PTuo4Kvs4DxhmkqGvsbgdMpq3JKkOLJ0_EMNz2lD9zqdOxVTHnRSV2_N3W3aZ_mCQb7uhsIWziyamcIazNi8yR9ij7nJ5gNJTEBafzfuyCX9LENr9wej9UFYbxW_unx2cb5UHs3X-e5kbHH9zNfauSzXbG4BNdGp5ytHXM45iMA94YFZqXdfowSlwMaINdGYeWaS1OJh9Z4RNZB87mryYpgaaoy8jV56zJGa-F_IqdhBmrcyjzmvI6OskvIUhy4Xsb0BjI-CpmFuPdaZhRgubZEoZfF6FeTtklJszw2UFUIBkYAO9CCi7tPjm0KOUSZcS10CjFwHjdYV6eYIZ7IyKP_m_jZBURmVVWsCSnr6lCvXwjqaa6o7GhMV0XAEVWcu2tvcFIzWtIy12zowkt5oD0CmLNVwCBlasBb8MfYr_mxALIwmpXgeXZ3mHxA5-ZK6-sXCrgg3nSNre5IHNF3sPJLom3iW5QJILbp2vH7YBAWyZTfYMp6-Tidt8jdXSlTcjmAU3pb4tP6jokKw3YXcD0Nw6q_YJcTn5y-5TmRk08aMBvx-5U_lcWJekEoC166chTOnXUQL8MV9tBtKY_6mAW7QL93i9lLaAYEiJO0yw21zJ92C4vvYS0SHkpwAgcCgkSTDxUSc7AbsrFiqPfnQymx5RhqRDUtLX4AB2RgMgJutzETjpGWiFpo-YtsJX3LSriejLlKkJjA6GnOkPfR-EfhzehEwemRrqcr7eoaWhzWnDT1m6fXUxJ5OkH1ykOPs-jn1pPBMS9kBZRH0ewtYir01wtjXeXE9PVqjFvdGINdYpnmmfEllAFHMVPR1uyTSKZ-FQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSuFxDZclUpeGewnTljcuwXtmAXMT6MB4FvIiTzgHQCKDFnGAW_t65Xtk0LVwQRNM2hqxStH7h0WP5WqoGZJQOmkignvA)