---
title: cupsd_config_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/cupsd_config_selinux"
---

# cupsd_config_selinux(8) - Linux man page

## Name

cupsd_config_selinux - Security Enhanced Linux Policy for the cupsd_config processes

## Description

Security-Enhanced Linux secures the cupsd_config processes via flexible mandatory access control.

The cupsd_config processes execute with the cupsd_config_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep cupsd_config_t**

## Entrypoints

The cupsd_config_t SELinux type can be entered via the "cupsd_config_exec_t" file type. The default entrypoint paths for the cupsd_config_t domain are the following:"

/usr/sbin/hal_lpadmin, /usr/libexec/hal_lpadmin, /usr/bin/cups-config-daemon, /usr/sbin/printconf-backend, /lib/udev/udev-configure-printer, /usr/libexec/cups-pk-helper-mechanism

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux cupsd_config policy is very flexible allowing users to setup their cupsd_config processes in as secure a method as possible.

The following process types are defined for cupsd_config:

**cupsd_config_t**

Note: **semanage permissive -a cupsd_config_t**

can be used to make the process type cupsd_config_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux cupsd_config policy is very flexible allowing users to setup their cupsd_config processes in as secure a method as possible.

The following file types are defined for cupsd_config:

**cupsd_config_exec_t**

- Set files with the cupsd_config_exec_t type, if you want to transition an executable to the cupsd_config_t domain.

**cupsd_config_var_run_t**

- Set files with the cupsd_config_var_run_t type, if you want to store the cupsd config files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type cupsd_config_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**cupsd_config_var_run_t**

/var/run/udev-configure-printer(/.*)?

**cupsd_etc_t**

/etc/cups(/.*)?

/usr/share/cups(/.*)?

**cupsd_log_t**

/var/log/cups(/.*)?

/var/log/turboprint.*

/usr/local/Brother/fax/.*.log.*

**cupsd_rw_etc_t**

/etc/printcap.*

/etc/cups/ppd(/.*)?

/var/cache/cups(/.*)?

/etc/cups/certs/.*

/etc/cups/lpoptions.*

/var/cache/foomatic(/.*)?

/usr/local/Brother/(.*/)?inf(/.*)?

/usr/local/Printer/(.*/)?inf(/.*)?

/etc/cups/cupsd.conf.*

/var/lib/cups/certs/.*

/opt/gutenprint/ppds(/.*)?

/etc/cups/classes.conf.*

/etc/cups/printers.conf.*

/etc/cups/subscriptions.*

/usr/local/linuxprinter/ppd(/.*)?

/var/cache/alchemist/printconf.*

/etc/alchemist/namespace/printconf(/.*)?

/etc/cups/certs

/etc/cups/ppds.dat

/var/lib/cups/certs

/usr/share/foomatic/db/oldprinterids

**cupsd_tmp_t**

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

**user_tmp_t**

/tmp/gconfd-.*

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **cupsd_config** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[cupsd_selinux](https://linux.die.net/man/8/cupsd_selinux)** (8), **[cupsd_selinux](https://linux.die.net/man/8/cupsd_selinux)** (8), **[cupsd_lpd_selinux](https://linux.die.net/man/8/cupsd_lpd_selinux)** (8)

## Referenced By

**[cups_pdf_selinux](https://linux.die.net/man/8/cups_pdf_selinux)** (8)