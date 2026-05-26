---
title: explain_munmap_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_munmap_or_die"
---

# explain_munmap_or_die(3) - Linux man page

## Name

explain_munmap_or_die - unmap a file or device from memory and report errors

## Synopsis

#include <libexplain/munmap.h>  
void explain_munmap_or_die(void *data, size_t data_size);  
int explain_munmap_on_error(void *data, size_t data_size);

## Description

The **explain_munmap_or_die** function is used to call the **[munmap](https://linux.die.net/man/2/munmap)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_munmap](https://linux.die.net/man/3/explain_munmap)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_munmap_on_error** function is used to call the **[munmap](https://linux.die.net/man/2/munmap)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_munmap](https://linux.die.net/man/3/explain_munmap)** (3) function, but still returns to the caller.

*data*

The data, exactly as to be passed to the **[munmap](https://linux.die.net/man/2/munmap)** (2) system call.
*data_size*
: The data_size, exactly as to be passed to the **[munmap](https://linux.die.net/man/2/munmap)** (2) system call.

## Return Value

The **explain_munmap_or_die** function only returns on success, see **[munmap](https://linux.die.net/man/2/munmap)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_munmap_on_error** function always returns the value return by the wrapped **[munmap](https://linux.die.net/man/2/munmap)** (2) system call.

## Example

The **explain_munmap_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_munmap_or_die(data, data_size);
  ```

## See Also

**[munmap](https://linux.die.net/man/2/munmap)** (2)

: unmap a file or device from memory

**[explain_munmap](https://linux.die.net/man/3/explain_munmap)** (3)
: explain **[munmap](https://linux.die.net/man/2/munmap)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBm2MNUw73l-nkDDEoGXQzk&pixel=true) ![https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/c7840b08-0ba8-42b4-8f1d-334cb461a88e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTgcemhssBlEvOvwqcp6TPM1074ekaenT7L2bgKqSJMR0_EgTXVPAhp6Dq1gu3-djGLnTJjOgEGGO6Duw5xWaRYRem7qQ)