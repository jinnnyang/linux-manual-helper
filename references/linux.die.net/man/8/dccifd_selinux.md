---
title: dccifd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/dccifd_selinux"
---

# dccifd_selinux(8) - Linux man page

## Name

dccifd_selinux - Security Enhanced Linux Policy for the dccifd processes

## Description

Security-Enhanced Linux secures the dccifd processes via flexible mandatory access control.

The dccifd processes execute with the dccifd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dccifd_t**

## Entrypoints

The dccifd_t SELinux type can be entered via the "dccifd_exec_t" file type. The default entrypoint paths for the dccifd_t domain are the following:"

/usr/libexec/dcc/dccifd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dccifd policy is very flexible allowing users to setup their dccifd processes in as secure a method as possible.

The following process types are defined for dccifd:

**dccifd_t**

Note: **semanage permissive -a dccifd_t**

can be used to make the process type dccifd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dccifd policy is very flexible allowing users to setup their dccifd processes in as secure a method as possible.

The following file types are defined for dccifd:

**dccifd_exec_t**

- Set files with the dccifd_exec_t type, if you want to transition an executable to the dccifd_t domain.

**dccifd_tmp_t**

- Set files with the dccifd_tmp_t type, if you want to store dccifd temporary files in the /tmp directories.

**dccifd_var_run_t**

- Set files with the dccifd_var_run_t type, if you want to store the dccifd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type dccifd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dcc_client_map_t**

/etc/dcc/map

/var/dcc/map

/var/lib/dcc/map

/var/run/dcc/map

**dcc_var_t**

/etc/dcc(/.*)?

/var/dcc(/.*)?

/var/lib/dcc(/.*)?

**dccifd_tmp_t**

**dccifd_var_run_t**

/etc/dcc/dccifd

/var/run/dcc/dccifd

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

**root_t**

/

/initrd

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **dccifd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)

## Referenced By

**[dcc_client_selinux](https://linux.die.net/man/8/dcc_client_selinux)** (8), **[dcc_dbclean_selinux](https://linux.die.net/man/8/dcc_dbclean_selinux)** (8), **[dccd_selinux](https://linux.die.net/man/8/dccd_selinux)** (8)