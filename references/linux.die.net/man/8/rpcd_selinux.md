---
title: rpcd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/rpcd_selinux"
---

# rpcd_selinux(8) - Linux man page

## Name

rpcd_selinux - Security Enhanced Linux Policy for the rpcd processes

## Description

Security-Enhanced Linux secures the rpcd processes via flexible mandatory access control.

The rpcd processes execute with the rpcd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep rpcd_t**

## Entrypoints

The rpcd_t SELinux type can be entered via the "rpcd_exec_t" file type. The default entrypoint paths for the rpcd_t domain are the following:"

/sbin/rpc..*, /usr/sbin/rpc..*, /sbin/sm-notify, /usr/sbin/rpc.idmapd, /usr/sbin/rpc.rquotad

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux rpcd policy is very flexible allowing users to setup their rpcd processes in as secure a method as possible.

The following process types are defined for rpcd:

**rpcd_t, rpcbind_t**

Note: **semanage permissive -a rpcd_t**

can be used to make the process type rpcd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux rpcd policy is very flexible allowing users to setup their rpcd processes in as secure a method as possible.

The following file types are defined for rpcd:

**rpcd_exec_t**

- Set files with the rpcd_exec_t type, if you want to transition an executable to the rpcd_t domain.

**rpcd_initrc_exec_t**

- Set files with the rpcd_initrc_exec_t type, if you want to transition an executable to the rpcd_initrc_t domain.

**rpcd_var_run_t**

- Set files with the rpcd_var_run_t type, if you want to store the rpcd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type rpcd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**rgmanager_tmp_t**

**root_t**

/

/initrd

**rpcd_var_run_t**

/var/run/rpc.statd(/.*)?

/var/run/rpc.statd.pid

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**var_lib_nfs_t**

/var/lib/nfs(/.*)?

**var_lib_t**

/opt/(.*/)?var/ **lib** (64)?(/.*)?

/var/lib(/.*)?

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **rpcd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[rpcbind_selinux](https://linux.die.net/man/8/rpcbind_selinux)** (8)