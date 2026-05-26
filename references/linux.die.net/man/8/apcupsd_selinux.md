---
title: apcupsd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/apcupsd_selinux"
---

# apcupsd_selinux(8) - Linux man page

## Name

apcupsd_selinux - Security Enhanced Linux Policy for the apcupsd processes

## Description

Security-Enhanced Linux secures the apcupsd processes via flexible mandatory access control.

The apcupsd processes execute with the apcupsd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep apcupsd_t**

## Entrypoints

The apcupsd_t SELinux type can be entered via the "apcupsd_exec_t" file type. The default entrypoint paths for the apcupsd_t domain are the following:"

/sbin/apcupsd, /usr/sbin/apcupsd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux apcupsd policy is very flexible allowing users to setup their apcupsd processes in as secure a method as possible.

The following process types are defined for apcupsd:

**apcupsd_t**

Note: **semanage permissive -a apcupsd_t**

can be used to make the process type apcupsd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux apcupsd policy is very flexible allowing users to setup their apcupsd processes in as secure a method as possible.

The following file types are defined for apcupsd:

**apcupsd_exec_t**

- Set files with the apcupsd_exec_t type, if you want to transition an executable to the apcupsd_t domain.

**apcupsd_initrc_exec_t**

- Set files with the apcupsd_initrc_exec_t type, if you want to transition an executable to the apcupsd_initrc_t domain.

**apcupsd_lock_t**

- Set files with the apcupsd_lock_t type, if you want to treat the files as apcupsd lock data, stored under the /var/lock directory

**apcupsd_log_t**

- Set files with the apcupsd_log_t type, if you want to treat the data as apcupsd log data, usually stored under the /var/log directory.

**apcupsd_tmp_t**

- Set files with the apcupsd_tmp_t type, if you want to store apcupsd temporary files in the /tmp directories.

**apcupsd_var_run_t**

- Set files with the apcupsd_var_run_t type, if you want to store the apcupsd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux apcupsd policy is very flexible allowing users to setup their apcupsd processes in as secure a method as possible.

The following port types are defined for apcupsd:

**apcupsd_port_t**
Default Defined Ports:
: tcp 3551 udp 3551

## Managed Files

The SELinux process type apcupsd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**apcupsd_lock_t**

**apcupsd_log_t**

/var/log/apcupsd.events.*

/var/log/apcupsd.status.*

**apcupsd_tmp_t**

**apcupsd_var_run_t**

/var/run/apcupsd.pid

**etc_runtime_t**

/[^/]+

/etc/mtab.*

/etc/blkid(/.*)?

/etc/nologin.*

/etc/smartd.conf.*

/etc/.fstab.hal..+

/etc/sysconfig/ip6?tables.save

/halt

/etc/motd

/fastboot

/poweroff

/etc/issue

/etc/cmtab

/forcefsck

/.autofsck

/.suspended

/fsckoptions

/etc/HOSTNAME

/.autorelabel

/etc/securetty

/etc/nohotplug

/etc/issue.net

/etc/killpower

/etc/ioctl.save

/etc/reader.conf

/etc/fstab.REVOKE

/etc/mtab.fuselock

/etc/network/ifstate

/etc/sysconfig/hwconf

/etc/ptal/ptal-printd-like

/etc/xorg.conf.d/00-system-setup-keyboard.conf

**initrc_tmp_t**

**initrc_var_run_t**

/var/run/utmp

/var/run/random-seed

/var/run/runlevel.dir

/var/run/setmixer_flag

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

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[apcupsd](https://linux.die.net/man/8/apcupsd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)