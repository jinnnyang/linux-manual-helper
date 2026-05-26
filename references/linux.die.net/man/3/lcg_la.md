---
title: lcg_la(3) - Linux man page
source: "https://linux.die.net/man/3/lcg_la"
---

# lcg_la(3) - Linux man page

## Name

lcg_la - get the list of aliases for a given LFN, GUID or SURL

## Synopsis

**#include "lcg_util.h"**

**int lcg_la (char *** *file* **, char *** *vo* **, char *** *conf_file* **, int** *insecure* **, char ***** *lfns* **);**

**int lcg_lax (char *** *file* **, char *** *vo* **, char *** *conf_file* **, int** *insecure* **, char ***** *lfns* **, char *** *errbuf* **, int** *errbufsz* **);**

**int lcg_la2 (char *** *file* **, int** *nobdii* **, char *** *vo* **, char ***** *lfns* **, char *** *errbuf* **, int** *errbufsz* **);**

## Description

**lcg_la** gets the list of aliases for a given LFN, GUID or SURL.

*file*
: specifies the Logical File Name, the Grid Unique IDentifier or the Site URL. An SURL scheme can be **sfn:** for a classical SE or **srm:** .

*nobdii*
: If set to a non-zero value, it means that you don't want to make BDII calls to get LFC endpoint. So, you have to define the environment variable 'LFC_HOST'.

*vo*
: specifies the Virtual Organization the user belongs to. If it is not specified, the environment variable LCG_GFAL_VO will be used.

*conf_file*
: This argument is actually ignored.

*insecure*
: This argument is actually ignored.

*lfns*
: will be set by the routine to the address of the array of pointers to the aliases. The application should free both the logical file names and the array of pointers.

*errbuf*
: specifies a buffer of size *errbufsz* to receive detailed error messages. If this pointer is NULL, the message goes to stderr. The pointer should not be NULL if the application is a daemon or is multi-threaded.

## Note

The environment variable LCG_GFAL_INFOSYS must point to the BDII, unless *nobdii* is set to a non-zero value. To use the RLS as catalog instead of the LFC, the environment variable LCG_CATALOG_TYPE must explicitely be set to "edg". By default, it is set to "lfc".

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **errno** is set appropriately.

## Errors

**ENOENT**
: The named file does not exist.

**EFAULT**
: *file* , *vo* or *lfns* is an invalid pointer.

**EINVAL**
: *file* has an invalid syntax.

**ECOMM**
: Communication error.

**ENAMETOOLONG**
: *vo* is too long.

**EPROTONOSUPPORT**
: Access method not supported.

## Files

**/opt/lcg/include/lcg_util.h**

**/opt/lcg/lib/liblcg_util.so**

## See Also

***[lcg_aa](https://linux.die.net/man/3/lcg_aa)** (3)* , ***[lcg_cp](https://linux.die.net/man/3/lcg_cp)** (3)* , ***[lcg_cr](https://linux.die.net/man/3/lcg_cr)** (3)* , ***[lcg_del](https://linux.die.net/man/3/lcg_del)** (3)* , ***[lcg_gt](https://linux.die.net/man/3/lcg_gt)** (3)* , ***lcg_la** (3)* , ***[lcg_lg](https://linux.die.net/man/3/lcg_lg)** (3)* , ***[lcg_lr](https://linux.die.net/man/3/lcg_lr)** (3)* , ***[lcg_ra](https://linux.die.net/man/3/lcg_ra)** (3)* , ***[lcg_rep](https://linux.die.net/man/3/lcg_rep)** (3)* , ***[lcg_rf](https://linux.die.net/man/3/lcg_rf)** (3)* , ***[lcg_sd](https://linux.die.net/man/3/lcg_sd)** (3)* , ***[lcg_stmd](https://linux.die.net/man/3/lcg_stmd)** (3)* , ***[lcg_uf](https://linux.die.net/man/3/lcg_uf)** (3)*

## Referenced By

**[lcg_get_checksum](https://linux.die.net/man/3/lcg_get_checksum)** (3), **[lcg_get_checksum_python](https://linux.die.net/man/3/lcg_get_checksum_python)** (3), **[lcg_set_transfer_callback](https://linux.die.net/man/3/lcg_set_transfer_callback)** (3)