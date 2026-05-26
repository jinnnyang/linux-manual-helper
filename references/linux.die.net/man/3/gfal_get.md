---
title: gfal_get(3) - Linux man page
source: "https://linux.die.net/man/3/gfal_get"
---

# gfal_get(3) - Linux man page

## Name

gfal_get - Asynchronous function to bring list of SURLs on line and get the corresponding TURLs.

## Synopsis

**#include "gfal_api.h"**

**int gfal_get (gfal_internal gfal, char *errbuf, int errbufsz);**

## Description

**gfal_get** is an asynchronous function to bring list of SURLs on line and get the corresponding TURLs. It is the asynchronous version of gfal_turlsfromsurls.

To check the status of the request and get the results, you must use ***[gfal_getstatus](https://linux.die.net/man/3/gfal_getstatus)** (3)* .

See ***[gfal_get_results](https://linux.die.net/man/3/gfal_get_results)** (3)* to be able to access results.

*gfal*
: **gfal_internal** object generated from user parameters.

*errbuf*
: allocated **char *** pointer in which a detailed error message may be stored.

*errbufsz*
: size allocated ofr the pointer *errbuf*

## Return Value

This routine returns 0 on a success, or -1 in case of error. In the latter case, **errno** is set appropriately. Moreover, you can get an error message from *errbuf* , if specified.

## Errors

**errno** indicates the type of error, but for detailled error message, you have to look into *errbuf* .

**EINVAL**
: The **gfal_internal** object is incorrect. It may be caused by freeing a user parameter which was in use in it, or by modifying this object by hand.

**EPROTONOSUPPORT**
: You try to make an action with a protocol which is not supported by the system.

**ENOMEM**
: Not enough free memory.

## See Also

***[gfal](https://linux.die.net/man/3/gfal)** (3)* , ***[gfal_request_new](https://linux.die.net/man/3/gfal_request_new)** (3)* , ***[gfal_internal_free](https://linux.die.net/man/3/gfal_internal_free)** (3)* , ***[gfal_init](https://linux.die.net/man/3/gfal_init)** (3)* , ***[gfal_deletesurls](https://linux.die.net/man/3/gfal_deletesurls)** (3)* , ***gfal_removedir** (3)* , ***[gfal_turlsfromsurls](https://linux.die.net/man/3/gfal_turlsfromsurls)** (3)* , ***[gfal_ls](https://linux.die.net/man/3/gfal_ls)** (3)* , ***gfal_get** (3)* , ***[gfal_getstatus](https://linux.die.net/man/3/gfal_getstatus)** (3)* , ***[gfal_prestage](https://linux.die.net/man/3/gfal_prestage)** (3)* , ***[gfal_prestagestatus](https://linux.die.net/man/3/gfal_prestagestatus)** (3)* , ***[gfal_pin](https://linux.die.net/man/3/gfal_pin)** (3)* , ***[gfal_release](https://linux.die.net/man/3/gfal_release)** (3)* , ***[gfal_abortrequest](https://linux.die.net/man/3/gfal_abortrequest)** (3)* , ***[gfal_abortfiles](https://linux.die.net/man/3/gfal_abortfiles)** (3)* , ***[gfal_set_xfer_done](https://linux.die.net/man/3/gfal_set_xfer_done)** (3)* , ***[gfal_set_xfer_running](https://linux.die.net/man/3/gfal_set_xfer_running)** (3)* , ***[gfal_get_ids](https://linux.die.net/man/3/gfal_get_ids)** (3)* , ***gfal_set_ids** (3)* , ***[gfal_get_results](https://linux.die.net/man/3/gfal_get_results)** (3)* ,

## Referenced By

**[gfal_abortfiles_python](https://linux.die.net/man/3/gfal_abortfiles_python)** (3), **[gfal_abortrequest_python](https://linux.die.net/man/3/gfal_abortrequest_python)** (3), **[gfal_bringonline](https://linux.die.net/man/3/gfal_bringonline)** (3), **[gfal_get_timeout_srm](https://linux.die.net/man/3/gfal_get_timeout_srm)** (3), **[gfal_set_timeout_srm](https://linux.die.net/man/3/gfal_set_timeout_srm)** (3), **[gfal_set_verbose](https://linux.die.net/man/3/gfal_set_verbose)** (3), **[gfal_set_verbose_python](https://linux.die.net/man/3/gfal_set_verbose_python)** (3)