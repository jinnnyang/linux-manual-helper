---
title: vpnc_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/vpnc_selinux"
---

# vpnc_selinux(8) - Linux man page

## Name

vpnc_selinux - Security Enhanced Linux Policy for the vpnc processes

## Description

Security-Enhanced Linux secures the vpnc processes via flexible mandatory access control.

The vpnc processes execute with the vpnc_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep vpnc_t**

## Entrypoints

The vpnc_t SELinux type can be entered via the "vpnc_exec_t" file type. The default entrypoint paths for the vpnc_t domain are the following:"

/sbin/vpnc, /usr/sbin/vpnc, /usr/bin/openconnect

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux vpnc policy is very flexible allowing users to setup their vpnc processes in as secure a method as possible.

The following process types are defined for vpnc:

**vpnc_t**

Note: **semanage permissive -a vpnc_t**

can be used to make the process type vpnc_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux vpnc policy is very flexible allowing users to setup their vpnc processes in as secure a method as possible.

The following file types are defined for vpnc:

**vpnc_exec_t**

- Set files with the vpnc_exec_t type, if you want to transition an executable to the vpnc_t domain.

**vpnc_tmp_t**

- Set files with the vpnc_tmp_t type, if you want to store vpnc temporary files in the /tmp directories.

**vpnc_var_run_t**

- Set files with the vpnc_var_run_t type, if you want to store the vpnc files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type vpnc_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**vpnc_tmp_t**

**vpnc_var_run_t**

/var/run/vpnc(/.*)?

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[vpnc](https://linux.die.net/man/8/vpnc)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)