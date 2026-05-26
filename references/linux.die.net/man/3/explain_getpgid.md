---
title: "explain_getpgid(3): explain getpgid errors - Linux man page"
source: "https://linux.die.net/man/3/explain_getpgid"
---

# explain_getpgid(3) - Linux man page

## Name

explain_getpgid - explain **[getpgid](https://linux.die.net/man/2/getpgid)** (2) errors

## Synopsis

#include <libexplain/getpgid.h>  
const char *explain_getpgid(pid_t pid);  
const char *explain_errno_getpgid(int errnum, pid_t pid);  
void explain_message_getpgid(char *message, int message_size, pid_t pid);  
void explain_message_errno_getpgid(char *message, int message_size, int errnum, pid_t pid);

## Description

These functions may be used to obtain explanations for errors returned by the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call.

**explain_getpgid**

const char *explain_getpgid(pid_t pid);

The **explain_getpgid** function is used to obtain an explanation of an error returned by the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*pid*

The original pid, exactly as passed to the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = getpgid(pid);  
  if (result < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_getpgid(pid));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getpgid_or_die](https://linux.die.net/man/3/explain_getpgid_or_die)** (3) function.

**explain_errno_getpgid**

const char *explain_errno_getpgid(int errnum, pid_t pid);

The **explain_errno_getpgid** function is used to obtain an explanation of an error returned by the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*pid*

The original pid, exactly as passed to the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = getpgid(pid);  
  if (result < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_getpgid(err, pid));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getpgid_or_die](https://linux.die.net/man/3/explain_getpgid_or_die)** (3) function.

**explain_message_getpgid**

void explain_message_getpgid(char *message, int message_size, pid_t pid);

The **explain_message_getpgid** function is used to obtain an explanation of an error returned by the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*pid*

The original pid, exactly as passed to the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = getpgid(pid);  
  if (result < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_getpgid(message, sizeof(message), pid);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getpgid_or_die](https://linux.die.net/man/3/explain_getpgid_or_die)** (3) function.

**explain_message_errno_getpgid**

void explain_message_errno_getpgid(char *message, int message_size, int errnum, pid_t pid);

The **explain_message_errno_getpgid** function is used to obtain an explanation of an error returned by the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*pid*

The original pid, exactly as passed to the **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  pid_t result = getpgid(pid);  
  if (result < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_getpgid(message, sizeof(message), err, pid);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getpgid_or_die](https://linux.die.net/man/3/explain_getpgid_or_die)** (3) function.

## See Also

**[getpgid](https://linux.die.net/man/2/getpgid)** (2)

: get process group

**[explain_getpgid_or_die](https://linux.die.net/man/3/explain_getpgid_or_die)** (3)
: get process group and report errors

## Copyright

libexplain version 0.52  
Copyright © 2011 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWF_obJruSgT-vWY_D1RI9gVNBbDc0u7XIqgun4YBjiHwjhWIS7wwNS3SuGC0kwu9QS81DnNcuXUj-rG875FlumMqruLbPudYgYHBFux1Rprb-G-_T87OvODQbJKl9pZ9Z5AoF0enFpyEJc9cCNjOBwRCJ88thUzqYeauk1uTcMB28ZoozyZVrhQb2s__vRb7Kp4XcqDIrlxJpfgiyIyLUK1flhcjiqZhQVQtx4HgD_LA2D24tiEUCNOBwGXmDTdLx1YpqYU5UjGUtCQV-Rdq7T780B6MYS9DbRRxT1uK_GkISXlQcsa-thRSdVyj0BmzmepWGeeUsvfvXrRGdOenLVLL1KrhFnk_AAchMCCDIwu0RTp47O3Zxid7gHSbQQHsmKBs6XOOOxr6whCl_D0SQhxv6F8T2JHEesmJt_EKHFs7xZrVQ5HF8CxaCj4ag0ZVBlnrmGExVmnSKX99mo1957b7aLjlv44KnnxsWXLHnZgWbywcGTfM_iwzD1DwKKY67F9xChXITzlst6tm6_jBtf0-Nb0uktjtLIFQE5tjkOxFt-7OvVGCDbnwHgturHAfSwi6IaESd75gWi8Tc_BRg6TldojGp0H8IAdaW6E0KHtecgkhMLQp4k2B32l0Aqf5J9CR3AaiG82xHbykwQbD1LKKjf-GEiIOTGVvtyyDRm9NVBVMm8SP_5WmfvJL5iJj7iGfHAuySipLQ4P4SZV6tPu3E1U-kO6aI3gZsWr5_VtpOEnzf8281COG1y2apFg6yVEeChKMI9NiU7wnVqIR2uHNVnAuwmNhrdI5T4qNOi58PiER_900UFulPkl4K3ZHcwL1WSugtayfHNO2O-VVJtKB0Sr_iWTd0Lg1IFdAJZ0qLL2-qzoP0DLKLqe7H9eGVYEPrhvfZGFCVx8irSkEavh02u1hlFtaGy53Nz_Su82dzBT1yFHV1BVJVWmMuUlMSSq2fza88HN_kepCmUppkuqrktjOZY19NoGDFFrnXYhAmbeG1ddfpOGiZrUmOjWBnFOagjfl9iP8oT6MmxTGVTFECZh6z5lC_RsoLpMTOmuwTyJafYUZAUud-lZu-epOs-C--8GfTTcwRfUES-dWmhkNS1pxndiSVtufkyJnZ4ETboK-becZgx0p1tU1SrPPDkKA4JcyUekKq3t9Yp5HNEHZOroifRCcX68MI_wyDoXEYbsaFeVWn19onFtrnrHIiacDl4KjM6UI_5Vzfhcme2IzFbZTKzm822obPaL_j-oPzLH1KBx15GQeTUtufLMLUIWPQVlbrTR874DgNnSfom6wDhh84FueRgK-lQfx2HFf0RKw3lPvmISmf0nUfULfLWgrJZY7-SlFtPBhxav9YH-aAxWo_BTydhU_eLndDdLFU2w753lG1gXE-xIJjv5Il9wTA9HLZ1-KVI8Y8xA0q1PU5M2xjKMc35KvvdjenlH9JY7GucJmVWFK_UOH8OkHTN1w2H8-k2wyO8t8SUD9jt4enLUix9nYdIIuAbGk---RPIhMZC5GPFc0tqvWodFCoO83p8jDNEyqQM8m77PwImlohrl40vS7TLz_89MP8M6yNq3-u55FfMQOpLB9-ibf1u51fu9dEoZuBwHXSGFpRRO0Acgr2hsryOaC8u4aAE_uXfk_CJil7G6-SmJylZOWtCVLMoG0xqhrgLZDIQBwwYxcyr0zp5Q4urwpYvUli_Gu0QB0qCN6FccKdGHTcrnCjb9SYZk8DyoHduRkQ8x47QN9PEH4sDfsm1oATOhd9jXkx_k-Z2axq1h6ssGajl2wg07Q8q8WGqfFwkLTgv22TmafNbwT19c_Rpyr6epRgMm1t3F46IOo9JiGCMKEHzfjmmoxv1OSqWHLnGsOivtAHAOG8P2441hUIFAO3J5SD7GoFs1xYRr8cc05KHKfKzwkvaj2SrLGcHXbpGpCQr8YeDPVQIddkfZFpQaUfEGrnVJzx0omGXr6hFNEhSqYShTPmGH7FJorlwneeQLv6Y_rYO848C8GlB38BdwATKwYXcMLAkOWiCa9-ZtiUdT2L_wN-5znUOGwuSSaincZH23ooLC7gQKLI6MtJtlckeGmVm8cGRqEd9lzdq2kwPRzlEZWoYW4WvSuIWSytXJyjjqXHvMy_e0YugMOMEk7XKbOMHRAcJaHWNLLxXx9VVCkOMTRPmP1BJAmJOCYIxg9oubWVBvnqtAL2TcTJ-DUUB-sHJe1oARbX5eZTwK-MZCkvKez-ioqikAoNBO5-RwKRWIH-NKN4CQ7OiiaMhETxT_vdSAsk13-zgy9vwnAkEaG93ah9Ts7E4aY1UFggQRbMW0gud5NHJLo2CaLnZ6WOBRpQjwGJMSNtpCT2EvofpSDfcI9FoR9LNNemhld-0BrlV_o-nw0vGCj7IpU3-4ckr7vqVidELnP3ZwKUaEvivTorZeERaFbU_LGiWH0wYyo_9-S1i0fUXa75JOKuDFkJWKzSlk-_dzNpCKHegZZTDYjDC8Os6OedlBM-qiQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQAdLx4PJIX3tkMKY_9Xoc9uIsXDCBtadYwAKfOqbh93o6aoqYoBWxsvekgJBpjyyVwIDle7UmVTzcnXde08r_5f2jYxQ)