---
title: hald_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/hald_selinux"
---

# hald_selinux(8) - Linux man page

## Name

hald_selinux - Security Enhanced Linux Policy for the hald processes

## Description

Security-Enhanced Linux secures the hald processes via flexible mandatory access control.

The hald processes execute with the hald_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep hald_t**

## Entrypoints

The hald_t SELinux type can be entered via the "hald_exec_t" file type. The default entrypoint paths for the hald_t domain are the following:"

/usr/sbin/hald, /usr/libexec/hal-hotplug-map, /etc/hal/device.d/printer_remove.hal, /etc/hal/capability.d/printer_update.hal

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux hald policy is very flexible allowing users to setup their hald processes in as secure a method as possible.

The following process types are defined for hald:

**hald_mac_t, hald_dccm_t, hald_sonypic_t, hald_acl_t, hald_t, hald_keymap_t**

Note: **semanage permissive -a hald_t**

can be used to make the process type hald_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux hald policy is very flexible allowing users to setup their hald processes in as secure a method as possible.

The following file types are defined for hald:

**hald_acl_exec_t**

- Set files with the hald_acl_exec_t type, if you want to transition an executable to the hald_acl_t domain.

**hald_cache_t**

- Set files with the hald_cache_t type, if you want to store the files under the /var/cache directory.

**hald_dccm_exec_t**

- Set files with the hald_dccm_exec_t type, if you want to transition an executable to the hald_dccm_t domain.

**hald_exec_t**

- Set files with the hald_exec_t type, if you want to transition an executable to the hald_t domain.

**hald_keymap_exec_t**

- Set files with the hald_keymap_exec_t type, if you want to transition an executable to the hald_keymap_t domain.

**hald_log_t**

- Set files with the hald_log_t type, if you want to treat the data as hald log data, usually stored under the /var/log directory.

**hald_mac_exec_t**

- Set files with the hald_mac_exec_t type, if you want to transition an executable to the hald_mac_t domain.

**hald_sonypic_exec_t**

- Set files with the hald_sonypic_exec_t type, if you want to transition an executable to the hald_sonypic_t domain.

**hald_tmp_t**

- Set files with the hald_tmp_t type, if you want to store hald temporary files in the /tmp directories.

**hald_var_lib_t**

- Set files with the hald_var_lib_t type, if you want to store the hald files under the /var/lib directory.

**hald_var_run_t**

- Set files with the hald_var_run_t type, if you want to store the hald files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type hald_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**cardmgr_var_run_t**

/var/lib/pcmcia(/.*)?

/var/run/stab

/var/run/cardmgr.pid

**dosfs_t**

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

**hald_cache_t**

/var/cache/hald(/.*)?

**hald_log_t**

/var/log/pm(/.*)?

/var/log/pm-.*.log.*

**hald_tmp_t**

**hald_var_lib_t**

/var/lib/hal(/.*)?

**hald_var_run_t**

/var/run/pm(/.*)?

/var/run/vbe.*

/var/run/hald(/.*)?

/var/run/synce.*

/var/run/pm-utils(/.*)?

/var/run/haldaemon.pid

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

**security_t**

**sysfs_t**

/sys(/.*)?

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**usbfs_t**

**virt_image_type**

all virtual image files

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[hald](https://linux.die.net/man/8/hald)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[hald_acl_selinux](https://linux.die.net/man/8/hald_acl_selinux)** (8), **[hald_dccm_selinux](https://linux.die.net/man/8/hald_dccm_selinux)** (8), **[hald_keymap_selinux](https://linux.die.net/man/8/hald_keymap_selinux)** (8), **[hald_mac_selinux](https://linux.die.net/man/8/hald_mac_selinux)** (8), **[hald_sonypic_selinux](https://linux.die.net/man/8/hald_sonypic_selinux)** (8)