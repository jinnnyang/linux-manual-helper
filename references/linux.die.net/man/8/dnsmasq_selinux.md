---
title: dnsmasq_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/dnsmasq_selinux"
---

# dnsmasq_selinux(8) - Linux man page

## Name

dnsmasq_selinux - Security Enhanced Linux Policy for the dnsmasq processes

## Description

Security-Enhanced Linux secures the dnsmasq processes via flexible mandatory access control.

The dnsmasq processes execute with the dnsmasq_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dnsmasq_t**

## Entrypoints

The dnsmasq_t SELinux type can be entered via the "dnsmasq_exec_t" file type. The default entrypoint paths for the dnsmasq_t domain are the following:"

/usr/sbin/dnsmasq

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dnsmasq policy is very flexible allowing users to setup their dnsmasq processes in as secure a method as possible.

The following process types are defined for dnsmasq:

**dnsmasq_t**

Note: **semanage permissive -a dnsmasq_t**

can be used to make the process type dnsmasq_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dnsmasq policy is very flexible allowing users to setup their dnsmasq processes in as secure a method as possible.

The following file types are defined for dnsmasq:

**dnsmasq_etc_t**

- Set files with the dnsmasq_etc_t type, if you want to store dnsmasq files in the /etc directories.

**dnsmasq_exec_t**

- Set files with the dnsmasq_exec_t type, if you want to transition an executable to the dnsmasq_t domain.

**dnsmasq_initrc_exec_t**

- Set files with the dnsmasq_initrc_exec_t type, if you want to transition an executable to the dnsmasq_initrc_t domain.

**dnsmasq_lease_t**

- Set files with the dnsmasq_lease_t type, if you want to treat the files as dnsmasq lease data.

**dnsmasq_var_log_t**

- Set files with the dnsmasq_var_log_t type, if you want to treat the data as dnsmasq var log data, usually stored under the /var/log directory.

**dnsmasq_var_run_t**

- Set files with the dnsmasq_var_run_t type, if you want to store the dnsmasq files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type dnsmasq_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**crond_var_run_t**

/var/run/crond?.pid

/var/run/crond?.reboot

/var/run/atd.pid

/var/run/fcron.pid

/var/run/fcron.fifo

/var/run/anacron.pid

**dnsmasq_lease_t**

/var/lib/dnsmasq(/.*)?

/var/lib/misc/dnsmasq.leases

**dnsmasq_var_log_t**

/var/log/dnsmasq.log.*

**dnsmasq_var_run_t**

/var/run/libvirt/network(/.*)?

/var/run/dnsmasq.pid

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

**virt_var_lib_t**

/var/lib/oz(/.*)?

/var/lib/libvirt(/.*)?

**virt_var_run_t**

/var/vdsm(/.*)?

/var/run/libvirt(/.*)?

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[dnsmasq](https://linux.die.net/man/8/dnsmasq)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)