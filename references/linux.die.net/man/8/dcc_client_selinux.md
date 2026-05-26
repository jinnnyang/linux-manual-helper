---
title: dcc_client_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/dcc_client_selinux"
---

# dcc_client_selinux(8) - Linux man page

## Name

dcc_client_selinux - Security Enhanced Linux Policy for the dcc_client processes

## Description

Security-Enhanced Linux secures the dcc_client processes via flexible mandatory access control.

The dcc_client processes execute with the dcc_client_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dcc_client_t**

## Entrypoints

The dcc_client_t SELinux type can be entered via the "dcc_client_exec_t" file type. The default entrypoint paths for the dcc_client_t domain are the following:"

/usr/bin/dccproc

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dcc_client policy is very flexible allowing users to setup their dcc_client processes in as secure a method as possible.

The following process types are defined for dcc_client:

**dcc_client_t**

Note: **semanage permissive -a dcc_client_t**

can be used to make the process type dcc_client_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dcc_client policy is very flexible allowing users to setup their dcc_client processes in as secure a method as possible.

The following file types are defined for dcc_client:

**dcc_client_exec_t**

- Set files with the dcc_client_exec_t type, if you want to transition an executable to the dcc_client_t domain.

**dcc_client_map_t**

- Set files with the dcc_client_map_t type, if you want to treat the files as dcc client map data.

**dcc_client_tmp_t**

- Set files with the dcc_client_tmp_t type, if you want to store dcc client temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type dcc_client_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dcc_client_map_t**

/etc/dcc/map

/var/dcc/map

/var/lib/dcc/map

/var/run/dcc/map

**dcc_client_tmp_t**

**dcc_var_t**

/etc/dcc(/.*)?

/var/dcc(/.*)?

/var/lib/dcc(/.*)?

**initrc_tmp_t**

**mnt_t**

/mnt(/[^/]*)

/mnt(/[^/]*)?

/rhev(/[^/]*)?

/media(/[^/]*)

/media(/[^/]*)?

/etc/rhgb(/.*)?

/media/.hal-.*

/net

/afs

/misc

/rhev

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **dcc_client** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[dcc_dbclean_selinux](https://linux.die.net/man/8/dcc_dbclean_selinux)** (8), **[dccd_selinux](https://linux.die.net/man/8/dccd_selinux)** (8), **[dccifd_selinux](https://linux.die.net/man/8/dccifd_selinux)** (8), **[dccm_selinux](https://linux.die.net/man/8/dccm_selinux)** (8)