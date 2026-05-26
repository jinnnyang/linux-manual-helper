---
title: lcg_sd_python(3) - Linux man page
source: "https://linux.die.net/man/3/lcg_sd_python"
---

# lcg_sd_python(3) - Linux man page

## Name

lcg_sd - set file status to "Done" for a given SURL in a specified

request

## Synopsis

**import lcg_util**

**(int** *returncode* **, string** *errmsg* **) lcg_sdxt (char *** *surl* **, int** *reqid* **, int** *fileid* **, string** *token* **, int** *oflag* **, int** *timeout)*

**(int** *returncode* **, string** *errmsg* **) lcg_sd3 (char *** *surl* **, int** *nobdii* **, int** *reqid* **, int** *fileid* **, string** *token* **, int** *timeout)*

## Description

**lcg_sd** sets file status to "Done" for a given SURL in a specified request. This is only meaningful if the space is managed by an SRM.

*surl*
: specifies the Site URL. An SURL starts with **srm:** .

*nobdii*
: If set to a non-zero value, it means that you don't want to make BDII calls to get SE type. So, you must provide the full endpoint in SURLs. The SE type is deduced from arguments. If you specify *reqtoken* (not NULL) it is a SRMv2 endpoint. Else it is a SRMv1 endpoint.

*reqid*
: is the request identifier returned by an SRM v1 get/put request or **lcg_gt** .

*fileid*
: is the file ordinal returned by an SRM v1 get/put request or **lcg_gt** .

*token*
: is the token returned by an SRM v2 get/put request or **lcg_gt** .

*oflag*
: must be zero if the request was an SRM get or if **lcg_gt** was called, it must be non-zero if the request was an SRM put.

*timeout*
: specifies the value of timeout (default 0).

*errbuf*
: specifies a buffer of size *errbufsz* to receive detailed error messages. If this pointer is NULL, the message goes to stderr. The pointer should not be NULL if the application is a daemon or is multi-threaded.

## Note

The environment variable LCG_GFAL_INFOSYS must point to the BDII, unless *nobdii* is set to a non-zero value.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **errno** is set appropriately.

## Errors

**ENOENT**
: The named file does not exist.

**EACCES**
: Permission denied.

**EFAULT**
: One of the arguments is an invalid pointer.

**EINVAL**
: *surl* has an invalid syntax.

**ECOMM**
: Communication error.

**EPROTONOSUPPORT**
: Access method not supported.

## See Also

***[lcg_aa_python](https://linux.die.net/man/3/lcg_aa_python)** (3)* , ***[lcg_cp_python](https://linux.die.net/man/3/lcg_cp_python)** (3)* , ***[lcg_cr_python](https://linux.die.net/man/3/lcg_cr_python)** (3)* , ***[lcg_del_python](https://linux.die.net/man/3/lcg_del_python)** (3)* , ***[lcg_gt_python](https://linux.die.net/man/3/lcg_gt_python)** (3)* , ***[lcg_la_python](https://linux.die.net/man/3/lcg_la_python)** (3)* , ***[lcg_lg_python](https://linux.die.net/man/3/lcg_lg_python)** (3)* , ***[lcg_lr_python](https://linux.die.net/man/3/lcg_lr_python)** (3)* , ***[lcg_ra_python](https://linux.die.net/man/3/lcg_ra_python)** (3)* , ***[lcg_rep_python](https://linux.die.net/man/3/lcg_rep_python)** (3)* , ***[lcg_rf_python](https://linux.die.net/man/3/lcg_rf_python)** (3)* , ***lcg_sd_python** (3)* , ***[lcg_stmd_python](https://linux.die.net/man/3/lcg_stmd_python)** (3)* , ***[lcg_uf_python](https://linux.die.net/man/3/lcg_uf_python)** (3)*