---
title: "explain_getrlimit(3): explain getrlimit errors - Linux man page"
source: "https://linux.die.net/man/3/explain_getrlimit"
---

# explain_getrlimit(3) - Linux man page

## Name

explain_getrlimit - explain **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) errors

## Synopsis

#include <libexplain/getrlimit.h>  
const char *explain_getrlimit(int resource, struct rlimit *rlim);  
const char *explain_errno_getrlimit(int errnum, int resource, struct rlimit *rlim);  
void explain_message_getrlimit(char *message, int message_size, int resource, struct rlimit *rlim);  
void explain_message_errno_getrlimit(char *message, int message_size, int errnum, int resource, struct rlimit *rlim);

## Description

These functions may be used to obtain explanations for errors returned by the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

**explain_getrlimit**

const char *explain_getrlimit(int resource, struct rlimit *rlim);

The **explain_getrlimit** function is used to obtain an explanation of an error returned by the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (getrlimit(resource, rlim) < 0)
  {
      fprintf(stderr, "%s\n", explain_getrlimit(resource, rlim));
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getrlimit_or_die](https://linux.die.net/man/3/explain_getrlimit_or_die)** (3) function.
*resource*
: The original resource, exactly as passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

*rlim*

The original rlim, exactly as passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**explain_errno_getrlimit**

const char *explain_errno_getrlimit(int errnum, int resource, struct rlimit *rlim);

The **explain_errno_getrlimit** function is used to obtain an explanation of an error returned by the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (getrlimit(resource, rlim) < 0)
  {
      int err = errno;
      fprintf(stderr, "%s\n", explain_errno_getrlimit(err, resource, rlim));
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getrlimit_or_die](https://linux.die.net/man/3/explain_getrlimit_or_die)** (3) function.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*resource*
: The original resource, exactly as passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

*rlim*

The original rlim, exactly as passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**explain_message_getrlimit**

void explain_message_getrlimit(char *message, int message_size, int resource, struct rlimit *rlim);

The **explain_message_getrlimit** function may be used to obtain an explanation of an error returned by the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (getrlimit(resource, rlim) < 0)
  {
      char message[3000];
      explain_message_getrlimit(message, sizeof(message), resource, rlim);
      fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getrlimit_or_die](https://linux.die.net/man/3/explain_getrlimit_or_die)** (3) function.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*resource*
: The original resource, exactly as passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

*rlim*

The original rlim, exactly as passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

**explain_message_errno_getrlimit**

void explain_message_errno_getrlimit(char *message, int message_size, int errnum, int resource, struct rlimit *rlim);

The **explain_message_errno_getrlimit** function may be used to obtain an explanation of an error returned by the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (getrlimit(resource, rlim) < 0)
  {
      int err = errno;
      char message[3000];
      explain_message_errno_getrlimit(message, sizeof(message),
          err, resource, rlim);
      fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getrlimit_or_die](https://linux.die.net/man/3/explain_getrlimit_or_die)** (3) function.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*resource*
: The original resource, exactly as passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

*rlim*

The original rlim, exactly as passed to the **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

## See Also

**[getrlimit](https://linux.die.net/man/2/getrlimit)** (2)

: get resource limits

**[explain_getrlimit_or_die](https://linux.die.net/man/3/explain_getrlimit_or_die)** (3)
: get resource limits and report errors

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXvuc_AEnMrqyOl84a6Kdqz9LYAD9Es9LGUiL4mHYBPD7L_9GHGIJ-LgLw8ag_fLi7vgAjsL8pLBoXkW-ARExmQLyWiEHKxt6u1oAV3yqnRhMX9S4Nox6WyaKykOSWGsX3DsrjwqEAtPLmIGzgmps8Cs_c11_vA4QxiBFvJgdnMqQMytyJvFLcwH_QjT1K5jpMl7ryHtiQJMgT-Y6O7Tve19jdooMTTQLPenK74JZNh0teNdCJtAOcv0mENiVb5GUXZ0f0YScQqncPvS6kdyslVeE6dlZkuCdNqVL4vYWGVHWIU_qV1OZpxoFW55qbVo7dCOz4JG8V5TIADuRaq1JRe8fDGk0Fd_WepHY0P75le_kzde33wkGwVJipe-rkRhyP_2nCnhUU-Cs9yrMvrLI7QSE10Rxog1ycpVSvx9bx6qm1G3vOguhscVVxTvDaxkVgUUskUKq-etinMLtsGKi9A5Du4dlLvIwnxR8_DyGM0mEJm0sDi8uzAaGlBeud0AkaHGk5C8hqOq-KXsRzwodCmLdG02lg8281VnOgo1bhKp7gEXPYaduIoVYDNHXd1clSeF576bDSZVtAmtCXL9sYkgPnIr0pv6AHNhE_dFx6yztBu2dShj37ls8qaXNHkebioa12h7uqowURqT5Idvq8C5qtkAtSQEPH0OtsHtwO-UW0gyEQlCSESyQgCztGmfQCD-fGcHV6GASWjYQH-qc2TU-UrHgjfH9bOb4HWhjw916tOyAPUVwQ4veY4oNmobJ2AY0J5AbPQ0rFl7wGsZl4AFvUjXgguWeViBSouq1r5ppfO-VizgFGAKEiCl3NVJr9n5d-n5AuOIgKtxWZGtMN4P-i74uTkciCgzdOKdo5mOpbpuUVokIoaWZc1XyTL_JS4jePw8KSWgz1tHkbaQ37Fb1mDVzkJTRyaorqMo04IwwZhAhjkah2UqyPPMOq3s-jVlp8fhiTvc_o9J_EMi-GnrU15bqPmmPn5SC8Gqa3ZQKgC_7_KnAuut0brgxZVr5JZebz7MEVOzK8wHjb2vgAXij77L4c-dibXwthdho5faIEXlBXyv62ZChRCue5jPfQ1aji2hFfw3kn7aZ4cvCr7n2Aet9yvBnTViSSZhJTDRprIp-BIzT52vXJusI0L1RXZhek5sauIdmu_D9ovMwJYVLYA3TFXFyqVhRDs_mzBcmqCijE-e_HMad8kz2Vcmt3f31soW6QGAkPTZ97rVYD_Gaz-kdBCNdC9rnumElwiSBLFHpA8Kr0132cmcy5XhPTaeXHqEtj7CVM96smaimG6EuKSM8-YsgkQU9yHCrlb4g1Bh7G_Kyb-1j2pDWEPM3O-lkpusqYcIGc1rx8zuHxd9PKkZ8hmxX4mfrsvPkKaqpR7_IUGfcip-gCiU7b85_ePnEdzfrlAUxM6_66zKVZ6cNx_W1xXciJ9hOBdIlf53d4KrSYS4-AYBHcpEhI_K0Dqp1qVIjcTtaS8QnoMLC_0eLNktaAcksi4jlccTjHeANw7dIvTr3_hs-igMw66fAflrzHdwY2jzbuqqgULREzzVMfi15nS60nH49V96Oi02yTA_l7xv4_N3J6MKc__qT_mUG4voqgYb_YESdzkymwj62mqp5YOkKV9Mh1_kXQ2KFgLblaBxJXK-c0cs9BV-rqjXaQGAsw88EHP5n0I-LsQQfsm2k_WkymgbFy_999oZfu-ataEApOnTirix49yp0SuB-JwNdEc_cFLqQduQRCPMKbNok2VFQOjz0820NYsRG7Kb3syyihcA5vvaiouejIm2Skrq_aU_W6rlKOHwFnyLWWFVPwz2Zq6X_xo_Lf8JDDWkABlQm0pGTFhi-4LrIs1NITVS9EW4XVSJAIhG1QWhb1lfAmG5nOF-Ff0OfxJqUkMFLuOML-9e3zZyft5jsyS6bXYLGB1HkXUgaYrEUpxUROqKGoPbqLhlZ_0uK9Xsl7dMpcO10HwELsd_ZA3GawAV9LAVCsldOvvtLPPug3ZNbvSsQZsVaO79vfckAA9DLTmPGXDNDje5nqf4J_WP4dQ3ah3nDjHKAJ4YeyWQ8yk7YMSATNpH3Z8XVkSOhtoAVg5J2yo_xN8uiK8ex_X1KpCF5eLPBC6llUmk2bC4CIeFiVlokBP-NoGEFGzkPgcay81OC9kmjJMSqQ908w5SXT5O8tXZBoczRCtDimnAGR8yc5NZmJzgip1-XCsifhqw5S825tCHcEU2JSCyi3l-rOash6HLuSY3Wsvd1TDCBPhkyK2KRNFncmIscWGxetknJ6O_wG9HOVTxOZ3_ybTo_2R9jFrdas-ok2PseGUoAqm-a004OUZYqUISQKrrbiMxQwSfnJQoJAbjQfuTRvelyPvk9JWzIcwQOdmwYW8KqX_ctvFsU0GuPuPlbWZmUOYMJ0EvXQjyS41JExPBQOf9Q0WinzgNTWTNf-NsXG5rHJJfr_UbGy7u1SCF1K7qUU5Tlwo8XZT_X9HHpswP-psf2BTmkI3JKQuKg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQNxOTWuOJnF53Nuao0oTh1DV1Bq5sQPVPkgM3EYfLHGgqT_yR8LgqnRMyjWfuk5NUQGevfwxw3GGKeAge4Ji3tc4irYw)