---
title: "fdatasync(3): synchronize data of file - Linux man pagetemu"
source: "https://linux.die.net/man/3/fdatasync"
---

# fdatasync(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

fdatasync - synchronize the data of a file ( **REALTIME** )

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>  
**

int fdatasync(int *fildes* **);  
**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPkXoyVIRehwQK_kkETnCVU&pixel=true) ![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTKMExOh1Ry522qpFBQn8HhVDELjr6fYwsEjF89cAES6C5zIRIbLp61KyHMqZrpfyVxPhV-AVafmfySEzDbOuJCB2L75g)

The *fdatasync* () function shall force all currently queued I/O operations associated with the file indicated by file descriptor *fildes* to the synchronized I/O completion state.

The functionality shall be equivalent to *fsync* () with the symbol _POSIX_SYNCHRONIZED_IO defined, with the exception that all I/O operations shall be completed as defined for synchronized I/O data integrity completion.

## Return Value

If successful, the *fdatasync* () function shall return the value 0; otherwise, the function shall return the value -1 and set *errno* to indicate the error. If the *fdatasync* () function fails, outstanding I/O operations are not guaranteed to have been completed.

## Errors

The *fdatasync* () function shall fail if:

**EBADF**
: The *fildes* argument is not a valid file descriptor open for writing.

**EINVAL**
: This implementation does not support synchronized I/O for this file.

In the event that any of the queued I/O operations fail, *fdatasync* () shall return the error conditions defined for *read* () and *write* ().

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

None.

## Future Directions

None.

## See Also

*aio_fsync* (), *fcntl* (), *fsync* (), *open* (), *read* (), *write* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[unistd.h](https://linux.die.net/include/unistd.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .