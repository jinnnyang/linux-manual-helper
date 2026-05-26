---
title: hotplug_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/hotplug_selinux"
---

# hotplug_selinux(8) - Linux man page

## Name

hotplug_selinux - Security Enhanced Linux Policy for the hotplug processes

## Description

Security-Enhanced Linux secures the hotplug processes via flexible mandatory access control.

The hotplug processes execute with the hotplug_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep hotplug_t**

## Entrypoints

The hotplug_t SELinux type can be entered via the "hotplug_etc_t,hotplug_exec_t" file types. The default entrypoint paths for the hotplug_t domain are the following:"

/etc/hotplug(/.*)?, /etc/hotplug.d/.*, /sbin/hotplug, /sbin/netplugd, /etc/hotplug/firmware.agent

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux hotplug policy is very flexible allowing users to setup their hotplug processes in as secure a method as possible.

The following process types are defined for hotplug:

**hotplug_t**

Note: **semanage permissive -a hotplug_t**

can be used to make the process type hotplug_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux hotplug policy is very flexible allowing users to setup their hotplug processes in as secure a method as possible.

The following file types are defined for hotplug:

**hotplug_etc_t**

- Set files with the hotplug_etc_t type, if you want to store hotplug files in the /etc directories.

**hotplug_exec_t**

- Set files with the hotplug_exec_t type, if you want to transition an executable to the hotplug_t domain.

**hotplug_var_run_t**

- Set files with the hotplug_var_run_t type, if you want to store the hotplug files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type hotplug_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dhcp_etc_t**

/etc/dhcpc.*

/etc/dhcp3(/.*)?

/etc/ **dhcpd** (6)?.conf

/etc/dhcp3?/dhclient.*

/etc/dhclient.*conf

/etc/dhcp/ **dhcpd** (6)?.conf

/etc/dhclient-script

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

**hotplug_var_run_t**

/var/run/usb(/.*)?

/var/run/hotplug(/.*)?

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

**sysfs_t**

/sys(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[hotplug](https://linux.die.net/man/8/hotplug)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)