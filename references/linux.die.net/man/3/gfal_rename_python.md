---
title: "gfal_rename_python(3): rename file/directory - Linux man page"
source: "https://linux.die.net/man/3/gfal_rename_python"
---

# gfal_rename_python(3) - Linux man page

## Name

gfal_rename - rename a file or a directory

## Synopsis

**import gfal**

**int gfal_rename (string** *old_name* **, string** *new_name* **)**

## Description

**gfal_rename** renames a file or a directory

*old_name* and *new_name* specify the old and new file names (this can only be a TURL in the current implementation).

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **errno** is set appropriately.

## Errors

**ENOENT**
: A component of *old_name* prefix does not exist.

**EACCES**
: Search permission is denied on a component of the file prefixes or write permission on the parent directories is denied or *old_name* is a directory and write permission is denied on *old_name* or *new_name* .

**EFAULT**
: *old_name* or *new_name* is a NULL pointer.

**ENOTDIR**
: A component of the file prefixes is not a directory.

**EINVAL**
: *old_name* or *new_name* has an invalid syntax.

**ECOMM**
: Communication error.

**EPROTONOSUPPORT**
: Access method not supported.

## See Also

***[gfal_python](https://linux.die.net/man/3/gfal_python)** (3)* **,** ***[gfal_init_python](https://linux.die.net/man/3/gfal_init_python)** (3)* **,** ***[gfal_internal_free_python](https://linux.die.net/man/3/gfal_internal_free_python)** (3)* **,** ***[gfal_deletesurls_python](https://linux.die.net/man/3/gfal_deletesurls_python)** (3)* **,** ***gfal_removedir_python** (3)* **,** ***[gfal_get_python](https://linux.die.net/man/3/gfal_get_python)** (3)* **,** ***[gfal_getstatus_python](https://linux.die.net/man/3/gfal_getstatus_python)** (3)* **,** ***[gfal_ls_python](https://linux.die.net/man/3/gfal_ls_python)** (3)* **,** ***[gfal_pin_python](https://linux.die.net/man/3/gfal_pin_python)** (3)* **,** ***[gfal_prestage_python](https://linux.die.net/man/3/gfal_prestage_python)** (3)* **,** ***[gfal_prestagestatus_python](https://linux.die.net/man/3/gfal_prestagestatus_python)** (3)* **,** ***[gfal_release_python](https://linux.die.net/man/3/gfal_release_python)** (3)* **,** ***[gfal_abortrequest_python](https://linux.die.net/man/3/gfal_abortrequest_python)** (3)* **,** ***[gfal_abortfiles_python](https://linux.die.net/man/3/gfal_abortfiles_python)** (3)* **,** ***[gfal_set_xfer_done_python](https://linux.die.net/man/3/gfal_set_xfer_done_python)** (3)* **,** ***[gfal_set_xfer_running_python](https://linux.die.net/man/3/gfal_set_xfer_running_python)** (3)* **,** ***[gfal_turlsfromsurls_python](https://linux.die.net/man/3/gfal_turlsfromsurls_python)** (3)* **,** ***[gfal_get_ids_python](https://linux.die.net/man/3/gfal_get_ids_python)** (3)* **,** ***gfal_set_ids_python** (3)* **,** ***[gfal_get_results_python](https://linux.die.net/man/3/gfal_get_results_python)** (3)* **,** ***[gfal_access_python](https://linux.die.net/man/3/gfal_access_python)** (3)* **,** ***[gfal_chmod_python](https://linux.die.net/man/3/gfal_chmod_python)** (3)* **,** ***[gfal_close_python](https://linux.die.net/man/3/gfal_close_python)** (3)* **,** ***[gfal_closedir_python](https://linux.die.net/man/3/gfal_closedir_python)** (3)* **,** ***[gfal_creat_python](https://linux.die.net/man/3/gfal_creat_python)** (3)* **,** ***[gfal_get_timeout_connect_python](https://linux.die.net/man/3/gfal_get_timeout_connect_python)** (3)* **,** ***[gfal_get_timeout_sendreceive_python](https://linux.die.net/man/3/gfal_get_timeout_sendreceive_python)** (3)* **,** ***[gfal_get_timeout_bdii_python](https://linux.die.net/man/3/gfal_get_timeout_bdii_python)** (3)* **,** ***[gfal_get_timeout_srm_python](https://linux.die.net/man/3/gfal_get_timeout_srm_python)** (3)* **,** ***[gfal_set_timeout_connect_python](https://linux.die.net/man/3/gfal_set_timeout_connect_python)** (3)* **,** ***[gfal_set_timeout_sendreceive_python](https://linux.die.net/man/3/gfal_set_timeout_sendreceive_python)** (3)* **,** ***[gfal_set_timeout_bdii_python](https://linux.die.net/man/3/gfal_set_timeout_bdii_python)** (3)* **,** ***[gfal_set_timeout_srm_python](https://linux.die.net/man/3/gfal_set_timeout_srm_python)** (3)* **,** ***[gfal_lseek_python](https://linux.die.net/man/3/gfal_lseek_python)** (3)* **,** ***[gfal_mkdir_python](https://linux.die.net/man/3/gfal_mkdir_python)** (3)* **,** ***[gfal_open_python](https://linux.die.net/man/3/gfal_open_python)** (3)* **,** ***[gfal_opendir_python](https://linux.die.net/man/3/gfal_opendir_python)** (3)* **,** ***[gfal_read_python](https://linux.die.net/man/3/gfal_read_python)** (3)* **,** ***gfal_rename_python** (3)* **,** ***[gfal_rmdir_python](https://linux.die.net/man/3/gfal_rmdir_python)** (3)* **,** ***[gfal_stat_python](https://linux.die.net/man/3/gfal_stat_python)** (3)* **,** ***[gfal_unlink_python](https://linux.die.net/man/3/gfal_unlink_python)** (3)* **,** ***[gfal_write_python](https://linux.die.net/man/3/gfal_write_python)** (3)* **,** ***[gfal_set_verbose_python](https://linux.die.net/man/3/gfal_set_verbose_python)** (3)* **,** ***[gfal_get_errno_python](https://linux.die.net/man/3/gfal_get_errno_python)** (3)* **,**

## Referenced By

**[gfal_bringonline_python](https://linux.die.net/man/3/gfal_bringonline_python)** (3)