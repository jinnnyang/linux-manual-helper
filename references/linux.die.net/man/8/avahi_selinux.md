---
title: avahi_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/avahi_selinux"
---

# avahi_selinux(8) - Linux man page

## Name

avahi_selinux - Security Enhanced Linux Policy for the avahi processes

## Description

Security-Enhanced Linux secures the avahi processes via flexible mandatory access control.

The avahi processes execute with the avahi_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep avahi_t**

## Entrypoints

The avahi_t SELinux type can be entered via the "avahi_exec_t" file type. The default entrypoint paths for the avahi_t domain are the following:"

/usr/sbin/avahi-daemon, /usr/sbin/avahi-autoipd, /usr/sbin/avahi-dnsconfd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux avahi policy is very flexible allowing users to setup their avahi processes in as secure a method as possible.

The following process types are defined for avahi:

**avahi_t**

Note: **semanage permissive -a avahi_t**

can be used to make the process type avahi_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. avahi policy is extremely flexible and has several booleans that allow you to manipulate the policy and run avahi with the tightest access possible.

If you want to allow Apache to communicate with avahi service via dbus, you must turn on the httpd_dbus_avahi boolean.

**setsebool -P httpd_dbus_avahi 1**

If you want to allow Apache to communicate with avahi service via dbus, you must turn on the httpd_dbus_avahi boolean.

**setsebool -P httpd_dbus_avahi 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux avahi policy is very flexible allowing users to setup their avahi processes in as secure a method as possible.

The following file types are defined for avahi:

**avahi_exec_t**

- Set files with the avahi_exec_t type, if you want to transition an executable to the avahi_t domain.

**avahi_initrc_exec_t**

- Set files with the avahi_initrc_exec_t type, if you want to transition an executable to the avahi_initrc_t domain.

**avahi_var_lib_t**

- Set files with the avahi_var_lib_t type, if you want to store the avahi files under the /var/lib directory.

**avahi_var_run_t**

- Set files with the avahi_var_run_t type, if you want to store the avahi files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type avahi_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**avahi_var_lib_t**

/var/lib/avahi-autoipd(/.*)?

**avahi_var_run_t**

/var/run/avahi-daemon(/.*)?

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

**net_conf_t**

/etc/ntpd?.conf.*

/etc/yp.conf.*

/etc/denyhosts.*

/etc/hosts.deny.*

/etc/resolv.conf.*

/etc/ntp/step-tickers.*

/etc/sysconfig/networking(/.*)?

/etc/sysconfig/network-scripts(/.*)?

/etc/sysconfig/network-scripts/.*resolv.conf

/etc/hosts

/etc/ethers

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

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **avahi** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)