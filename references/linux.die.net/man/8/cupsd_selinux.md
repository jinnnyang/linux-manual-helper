---
title: cupsd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/cupsd_selinux"
---

# cupsd_selinux(8) - Linux man page

## Name

cupsd_selinux - Security Enhanced Linux Policy for the cupsd processes

## Description

Security-Enhanced Linux secures the cupsd processes via flexible mandatory access control.

The cupsd processes execute with the cupsd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep cupsd_t**

## Entrypoints

The cupsd_t SELinux type can be entered via the "cupsd_exec_t" file type. The default entrypoint paths for the cupsd_t domain are the following:"

/usr/sbin/cupsd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux cupsd policy is very flexible allowing users to setup their cupsd processes in as secure a method as possible.

The following process types are defined for cupsd:

**cupsd_t, cupsd_config_t, cupsd_lpd_t, cups_pdf_t**

Note: **semanage permissive -a cupsd_t**

can be used to make the process type cupsd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux cupsd policy is very flexible allowing users to setup their cupsd processes in as secure a method as possible.

The following file types are defined for cupsd:

**cupsd_config_exec_t**

- Set files with the cupsd_config_exec_t type, if you want to transition an executable to the cupsd_config_t domain.

**cupsd_config_var_run_t**

- Set files with the cupsd_config_var_run_t type, if you want to store the cupsd config files under the /run directory.

**cupsd_etc_t**

- Set files with the cupsd_etc_t type, if you want to store cupsd files in the /etc directories.

**cupsd_exec_t**

- Set files with the cupsd_exec_t type, if you want to transition an executable to the cupsd_t domain.

**cupsd_initrc_exec_t**

- Set files with the cupsd_initrc_exec_t type, if you want to transition an executable to the cupsd_initrc_t domain.

**cupsd_interface_t**

- Set files with the cupsd_interface_t type, if you want to treat the files as cupsd interface data.

**cupsd_lock_t**

- Set files with the cupsd_lock_t type, if you want to treat the files as cupsd lock data, stored under the /var/lock directory

**cupsd_log_t**

- Set files with the cupsd_log_t type, if you want to treat the data as cupsd log data, usually stored under the /var/log directory.

**cupsd_lpd_exec_t**

- Set files with the cupsd_lpd_exec_t type, if you want to transition an executable to the cupsd_lpd_t domain.

**cupsd_lpd_tmp_t**

- Set files with the cupsd_lpd_tmp_t type, if you want to store cupsd lpd temporary files in the /tmp directories.

**cupsd_lpd_var_run_t**

- Set files with the cupsd_lpd_var_run_t type, if you want to store the cupsd lpd files under the /run directory.

**cupsd_rw_etc_t**

- Set files with the cupsd_rw_etc_t type, if you want to store cupsd rw files in the /etc directories.

**cupsd_tmp_t**

- Set files with the cupsd_tmp_t type, if you want to store cupsd temporary files in the /tmp directories.

**cupsd_var_run_t**

- Set files with the cupsd_var_run_t type, if you want to store the cupsd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type cupsd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**cupsd_interface_t**

/etc/cups/interfaces(/.*)?

**cupsd_lock_t**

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

**cupsd_var_run_t**

/var/ccpd(/.*)?

/var/ekpd(/.*)?

/var/run/cups(/.*)?

/var/turboprint(/.*)?

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

**initrc_tmp_t**

**krb5_host_rcache_t**

/var/cache/krb5rcache(/.*)?

/var/tmp/host_0

/var/tmp/HTTP_23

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

**pcscd_var_run_t**

/var/run/pcscd.events(/.*)?

/var/run/pcscd.pid

/var/run/pcscd.pub

/var/run/pcscd.comm

**print_spool_t**

/var/spool/lpd(/.*)?

/var/spool/cups(/.*)?

/var/spool/cups-pdf(/.*)?

**root_t**

/

/initrd

**samba_var_t**

/var/lib/samba(/.*)?

/var/cache/samba(/.*)?

/var/spool/samba(/.*)?

/var/nmbd/unexpected(/.*)?

**security_t**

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

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[cupsd](https://linux.die.net/man/8/cupsd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[cups_pdf_selinux](https://linux.die.net/man/8/cups_pdf_selinux)** (8), **[cupsd_config_selinux](https://linux.die.net/man/8/cupsd_config_selinux)** (8), **[cupsd_lpd_selinux](https://linux.die.net/man/8/cupsd_lpd_selinux)** (8)