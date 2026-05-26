---
title: cups_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/cups_selinux"
---

# cups_selinux(8) - Linux man page

## Name

cups_selinux - Security Enhanced Linux Policy for the cups processes

## Description

SELinux Linux secures **cups** (Common UNIX printing system) processes via flexible mandatory access control.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux cups policy is very flexible allowing users to setup their cups processes in as secure a method as possible.

The following file types are defined for cups:

**cups_pdf_exec_t**

- Set files with the cups_pdf_exec_t type, if you want to transition an executable to the cups_pdf_t domain.

Paths:
: /usr/lib/cups/backend/cups-pdf, /usr/lib64/cups/backend/cups-pdf

**cups_pdf_tmp_t**

- Set files with the cups_pdf_tmp_t type, if you want to store cups pdf temporary files in the /tmp directories.

**cupsd_config_exec_t**

- Set files with the cupsd_config_exec_t type, if you want to transition an executable to the cupsd_config_t domain.
Paths:
: /usr/sbin/printconf-backend, /usr/sbin/hal_lpadmin, /usr/libexec/cups-pk-helper-mechanism, /usr/libexec/hal_lpadmin, /lib/udev/udev-configure-printer, /usr/bin/cups-config-daemon

**cupsd_config_var_run_t**

- Set files with the cupsd_config_var_run_t type, if you want to store the cupsd config files under the /run directory.

**cupsd_etc_t**

- Set files with the cupsd_etc_t type, if you want to store cupsd files in the /etc directories.
Paths:
: /usr/share/cups(/.*)?, /etc/cups(/.*)?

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
Paths:
: /var/log/cups(/.*)?, /usr/local/Brother/fax/.*.log, /var/log/turboprint.*

**cupsd_lpd_exec_t**

- Set files with the cupsd_lpd_exec_t type, if you want to transition an executable to the cupsd_lpd_t domain.
Paths:
: /usr/lib/cups/daemon/cups-lpd, /usr/lib64/cups/daemon/cups-lpd

**cupsd_lpd_tmp_t**

- Set files with the cupsd_lpd_tmp_t type, if you want to store cupsd lpd temporary files in the /tmp directories.

**cupsd_lpd_var_run_t**

- Set files with the cupsd_lpd_var_run_t type, if you want to store the cupsd lpd files under the /run directory.

**cupsd_rw_etc_t**

- Set files with the cupsd_rw_etc_t type, if you want to store cupsd rw files in the /etc directories.
Paths:
: /etc/cups/lpoptions.*, /etc/cups/subscriptions.*, /usr/local/Brother/(.*/)?inf(/.*)?, /etc/cups/ppd(/.*)?, /opt/gutenprint/ppds(/.*)?, /etc/printcap.*, /etc/alchemist/namespace/printconf(/.*)?, /usr/local/Printer/(.*/)?inf(/.*)?, /var/lib/cups/certs, /usr/local/linuxprinter/ppd(/.*)?, /etc/cups/ppds.dat, /etc/cups/certs, /etc/cups/certs/.*, /etc/cups/printers.conf.*, /var/lib/cups/certs/.*, /var/cache/foomatic(/.*)?, /etc/cups/classes.conf.*, /var/cache/alchemist/printconf.*, /etc/cups/cupsd.conf.*, /var/cache/cups(/.*)?, /usr/share/foomatic/db/oldprinterids

**cupsd_tmp_t**

- Set files with the cupsd_tmp_t type, if you want to store cupsd temporary files in the /tmp directories.

**cupsd_var_run_t**

- Set files with the cupsd_var_run_t type, if you want to store the cupsd files under the /run directory.
Paths:
: /var/ccpd(/.*)?, /var/ekpd(/.*)?, /var/turboprint(/.*)?, /var/run/cups(/.*)?

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux cups policy is very flexible allowing users to setup their cups processes in as secure a method as possible.

The following process types are defined for cups:

**cupsd_t, cupsd_config_t, cupsd_lpd_t, cups_pdf_t**

Note: **semanage permissive -a PROCESS_TYPE** can be used to make a process type permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was autogenerated by genman.py.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **cups** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1)