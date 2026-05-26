---
title: hplip_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/hplip_selinux"
---

# hplip_selinux(8) - Linux man page

## Name

hplip_selinux - Security Enhanced Linux Policy for the hplip processes

## Description

Security-Enhanced Linux secures the hplip processes via flexible mandatory access control.

The hplip processes execute with the hplip_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep hplip_t**

## Entrypoints

The hplip_t SELinux type can be entered via the "hplip_exec_t" file type. The default entrypoint paths for the hplip_t domain are the following:"

/usr/sbin/hp-[^/]+, /usr/share/hplip/.*.py, /usr/lib/cups/backend/hp.*, /usr/lib64/cups/backend/hp.*, /usr/bin/hpijs, /usr/sbin/hpiod

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux hplip policy is very flexible allowing users to setup their hplip processes in as secure a method as possible.

The following process types are defined for hplip:

**hplip_t**

Note: **semanage permissive -a hplip_t**

can be used to make the process type hplip_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux hplip policy is very flexible allowing users to setup their hplip processes in as secure a method as possible.

The following file types are defined for hplip:

**hplip_etc_t**

- Set files with the hplip_etc_t type, if you want to store hplip files in the /etc directories.

**hplip_exec_t**

- Set files with the hplip_exec_t type, if you want to transition an executable to the hplip_t domain.

**hplip_tmp_t**

- Set files with the hplip_tmp_t type, if you want to store hplip temporary files in the /tmp directories.

**hplip_var_lib_t**

- Set files with the hplip_var_lib_t type, if you want to store the hplip files under the /var/lib directory.

**hplip_var_run_t**

- Set files with the hplip_var_run_t type, if you want to store the hplip files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux hplip policy is very flexible allowing users to setup their hplip processes in as secure a method as possible.

The following port types are defined for hplip:

**hplip_port_t**
Default Defined Ports:
: tcp 1782,2207,2208,8290,50000,50002,8292,9100,9101,9102,9220,9221,9222,9280,9281,9282,9290,9291

## Managed Files

The SELinux process type hplip_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**anon_inodefs_t**

**cupsd_tmp_t**

**hplip_var_lib_t**

/var/lib/hp(/.*)?

**hplip_var_run_t**

/var/run/hp.*.pid

/var/run/hp.*.port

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

**print_spool_t**

/var/spool/lpd(/.*)?

/var/spool/cups(/.*)?

/var/spool/cups-pdf(/.*)?

**root_t**

/

/initrd

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**usbfs_t**

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **hplip** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)