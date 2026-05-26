---
title: gfal_set_timeout_sendreceive_python(3) - Linux man page
source: "https://linux.die.net/man/3/gfal_set_timeout_sendreceive_python"
---

# gfal_set_timeout_sendreceive_python(3) - Linux man page

## Name

gfal_set_timeout_* - Set several timeouts

## Synopsis

**import gfal**

**gfal_set_timeout_connect (int** *value* **)**

**gfal_set_timeout_sendreceive (int** *value* **)**

**gfal_set_timeout_bdii (int** *value* **)**

**gfal_set_timeout_srm (int** *value* **)**

## Description

**gfal_set_timeout_connect** Sets the connect timeout, used when connecting to a remote host. The connection will be aborted if the remote host doesn't reply after *value* seconds.

**gfal_set_timeout_sendreceive** Sets the send/receive data timeout, used when transferring data to/from a remote host. The connection will be aborted if no data is transfered after *value* seconds.

**gfal_set_timeout_bdii** Sets the BDII timeout, used when searching information into BDII. The connection will be aborted if the search is longer than *value* seconds.

**gfal_set_timeout_srm** Sets the SRM timeout, used when doing an asynchronous SRM request. The request will be aborted if it is still queued after *value* seconds.

## See Also

***[gfal_python](https://linux.die.net/man/3/gfal_python)** (3)* , ***gfal_request_new_python** (3)* , ***[gfal_internal_free_python](https://linux.die.net/man/3/gfal_internal_free_python)** (3)* , ***[gfal_init_python](https://linux.die.net/man/3/gfal_init_python)** (3)* , ***[gfal_deletesurls_python](https://linux.die.net/man/3/gfal_deletesurls_python)** (3)* , ***gfal_removedir_python** (3)* , ***[gfal_turlsfromsurls_python](https://linux.die.net/man/3/gfal_turlsfromsurls_python)** (3)* , ***[gfal_ls_python](https://linux.die.net/man/3/gfal_ls_python)** (3)* , ***[gfal_get_python](https://linux.die.net/man/3/gfal_get_python)** (3)* , ***[gfal_getstatus_python](https://linux.die.net/man/3/gfal_getstatus_python)** (3)* , ***[gfal_prestage_python](https://linux.die.net/man/3/gfal_prestage_python)** (3)* , ***[gfal_prestagestatus_python](https://linux.die.net/man/3/gfal_prestagestatus_python)** (3)* , ***[gfal_pin_python](https://linux.die.net/man/3/gfal_pin_python)** (3)* , ***[gfal_release_python](https://linux.die.net/man/3/gfal_release_python)** (3)* , ***[gfal_abortrequest_python](https://linux.die.net/man/3/gfal_abortrequest_python)** (3)* , ***[gfal_abortfiles_python](https://linux.die.net/man/3/gfal_abortfiles_python)** (3)* , ***[gfal_set_xfer_done_python](https://linux.die.net/man/3/gfal_set_xfer_done_python)** (3)* , ***[gfal_set_xfer_running_python](https://linux.die.net/man/3/gfal_set_xfer_running_python)** (3)* , ***[gfal_get_ids_python](https://linux.die.net/man/3/gfal_get_ids_python)** (3)* , ***gfal_set_ids_python** (3)* , ***[gfal_get_results_python](https://linux.die.net/man/3/gfal_get_results_python)** (3)* , ***[gfal_access_python](https://linux.die.net/man/3/gfal_access_python)** (3)* **,** ***[gfal_chmod_python](https://linux.die.net/man/3/gfal_chmod_python)** (3)* **,** ***[gfal_close_python](https://linux.die.net/man/3/gfal_close_python)** (3)* **,** ***[gfal_closedir_python](https://linux.die.net/man/3/gfal_closedir_python)** (3)* **,** ***[gfal_creat_python](https://linux.die.net/man/3/gfal_creat_python)** (3)* **,** ***[gfal_get_timeout_connect_python](https://linux.die.net/man/3/gfal_get_timeout_connect_python)** (3)* **,** ***[gfal_get_timeout_sendreceive_python](https://linux.die.net/man/3/gfal_get_timeout_sendreceive_python)** (3)* **,** ***[gfal_get_timeout_bdii_python](https://linux.die.net/man/3/gfal_get_timeout_bdii_python)** (3)* **,** ***[gfal_get_timeout_srm_python](https://linux.die.net/man/3/gfal_get_timeout_srm_python)** (3)* **,** ***gfal_set_timeout_connect_python** (3)* **,** ***gfal_set_timeout_sendreceive_python** (3)* **,** ***gfal_set_timeout_bdii_python** (3)* **,** ***gfal_set_timeout_srm_python** (3)* **,** ***[gfal_lseek_python](https://linux.die.net/man/3/gfal_lseek_python)** (3)* **,** ***[gfal_mkdir_python](https://linux.die.net/man/3/gfal_mkdir_python)** (3)* **,** ***[gfal_open_python](https://linux.die.net/man/3/gfal_open_python)** (3)* **,** ***[gfal_opendir_python](https://linux.die.net/man/3/gfal_opendir_python)** (3)* **,** ***[gfal_read_python](https://linux.die.net/man/3/gfal_read_python)** (3)* **,** ***[gfal_rename_python](https://linux.die.net/man/3/gfal_rename_python)** (3)* **,** ***[gfal_rmdir_python](https://linux.die.net/man/3/gfal_rmdir_python)** (3)* **,** ***[gfal_stat_python](https://linux.die.net/man/3/gfal_stat_python)** (3)* **,** ***[gfal_unlink_python](https://linux.die.net/man/3/gfal_unlink_python)** (3)* **,** ***[gfal_write_python](https://linux.die.net/man/3/gfal_write_python)** (3)* **,** ***[gfal_set_verbose_python](https://linux.die.net/man/3/gfal_set_verbose_python)** (3)* **,** ***[gfal_get_errno_python](https://linux.die.net/man/3/gfal_get_errno_python)** (3)* **,**

## Referenced By

**[gfal_bringonline_python](https://linux.die.net/man/3/gfal_bringonline_python)** (3)