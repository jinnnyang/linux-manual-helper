---
title: gfal_internal_free(3) - Linux man page
source: "https://linux.die.net/man/3/gfal_internal_free"
---

# gfal_internal_free(3) - Linux man page

## Name

gfal_internal_free - frees gfal_internal objects

## Synopsis

**#include "gfal_api.h"**

**void gfal_internal_free (gfal_internal gfal);**

## Description

**gfal_internal_free** frees **gfal_internal** objects with all results which are included. But it **DOESN'T FREE** parts of the initial **gfal_request** object which are used in it.

*gfal*
: **gfal_internal** object to free.

## See Also

***[gfal](https://linux.die.net/man/3/gfal)** (3)* , ***[gfal_request_new](https://linux.die.net/man/3/gfal_request_new)** (3)* , ***gfal_internal_free** (3)* , ***[gfal_init](https://linux.die.net/man/3/gfal_init)** (3)* , ***[gfal_deletesurls](https://linux.die.net/man/3/gfal_deletesurls)** (3)* , ***gfal_removedir** (3)* , ***[gfal_turlsfromsurls](https://linux.die.net/man/3/gfal_turlsfromsurls)** (3)* , ***[gfal_ls](https://linux.die.net/man/3/gfal_ls)** (3)* , ***[gfal_get](https://linux.die.net/man/3/gfal_get)** (3)* , ***[gfal_getstatus](https://linux.die.net/man/3/gfal_getstatus)** (3)* , ***[gfal_prestage](https://linux.die.net/man/3/gfal_prestage)** (3)* , ***[gfal_prestagestatus](https://linux.die.net/man/3/gfal_prestagestatus)** (3)* , ***[gfal_pin](https://linux.die.net/man/3/gfal_pin)** (3)* , ***[gfal_release](https://linux.die.net/man/3/gfal_release)** (3)* , ***[gfal_abortrequest](https://linux.die.net/man/3/gfal_abortrequest)** (3)* , ***[gfal_abortfiles](https://linux.die.net/man/3/gfal_abortfiles)** (3)* , ***[gfal_set_xfer_done](https://linux.die.net/man/3/gfal_set_xfer_done)** (3)* , ***[gfal_set_xfer_running](https://linux.die.net/man/3/gfal_set_xfer_running)** (3)* , ***[gfal_get_ids](https://linux.die.net/man/3/gfal_get_ids)** (3)* , ***gfal_set_ids** (3)* , ***[gfal_get_results](https://linux.die.net/man/3/gfal_get_results)** (3)* ,

## Referenced By

**[gfal_bringonline](https://linux.die.net/man/3/gfal_bringonline)** (3), **[gfal_get_timeout_srm](https://linux.die.net/man/3/gfal_get_timeout_srm)** (3), **[gfal_set_timeout_srm](https://linux.die.net/man/3/gfal_set_timeout_srm)** (3), **[gfal_set_verbose](https://linux.die.net/man/3/gfal_set_verbose)** (3), **[gfal_set_verbose_python](https://linux.die.net/man/3/gfal_set_verbose_python)** (3)