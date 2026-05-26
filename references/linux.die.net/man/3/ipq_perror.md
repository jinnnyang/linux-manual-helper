---
title: "ipq_perror(3): libipq error handling routines - Linux man page"
source: "https://linux.die.net/man/3/ipq_perror"
---

# ipq_perror(3) - Linux man page

## Name

ipq_errstr, ipq_perror -- libipq error handling routines

## Synopsis

**#include <[linux/netfilter.h](https://linux.die.net/include/linux/netfilter.h)>**  
**#include <libipq.h>**

**char *ipq_errstr(** *void* **);**  
**void ipq_perror(const char *** *s* **);**

## Description

The **ipq_errstr** function returns a descriptive error message based on the current value of the internal **ipq_errno** variable. All libipq API functions set this internal variable upon failure.

The **ipq_perror** function prints an error message to stderr corresponding to the current value of the internal **ipq_error** variable, and the global **errno** variable (if set). The error message is prefixed with the string *s* as supplied by the application. If *s* is NULL, the error message is prefixed with the string "ERROR".

## Return Value

**ipq_errstr** returns an error message as outlined above.

## Bugs

None known.

## Author

James Morris <[jmorris@intercode.com.au](mailto:jmorris@intercode.com.au)>

## Copyright

Copyright © 2000-2001 Netfilter Core Team.

Distributed under the GNU General Public License.

## See Also

***[iptables](https://linux.die.net/man/8/iptables)** (8)* , ***[libipq](https://linux.die.net/man/3/libipq)** (3)* .