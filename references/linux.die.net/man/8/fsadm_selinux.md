---
title: fsadm_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/fsadm_selinux"
---

# fsadm_selinux(8) - Linux man page

## Name

fsadm_selinux - Security Enhanced Linux Policy for the fsadm processes

## Description

Security-Enhanced Linux secures the fsadm processes via flexible mandatory access control.

The fsadm processes execute with the fsadm_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep fsadm_t**

## Entrypoints

The fsadm_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,fsadm_exec_t" file types. The default entrypoint paths for the fsadm_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /sbin/fsck.*, /sbin/mkfs.*, /sbin/jfs_.*, /sbin/swapon.*, /sbin/resize.*fs, /sbin/losetup.*, /sbin/reiserfs(ck|tune), /sbin/dump, /sbin/partx, /sbin/fdisk, /sbin/blkid, /sbin/sfdisk, /usr/bin/raw, /sbin/parted, /sbin/mke2fs, /sbin/mke4fs, /sbin/mkraid, /sbin/lsraid, /sbin/hdparm, /sbin/e4fsck, /sbin/findfs, /sbin/e2fsck, /sbin/cfdisk, /sbin/tune2fs, /sbin/mkdosfs, /sbin/e2label, /sbin/dosfsck, /sbin/dumpe2fs, /sbin/blockdev, /sbin/raidstart, /sbin/scsi_info, /sbin/partprobe, /sbin/mkreiserfs, /sbin/raidautorun, /usr/bin/syslinux, /sbin/install-mbr, /usr/sbin/smartctl, /sbin/make_reiser4, /usr/sbin/clubufflush, /usr/bin/scsi_unique_id, /usr/bin/partition_uuid

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux fsadm policy is very flexible allowing users to setup their fsadm processes in as secure a method as possible.

The following process types are defined for fsadm:

**fsadm_t**

Note: **semanage permissive -a fsadm_t**

can be used to make the process type fsadm_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux fsadm policy is very flexible allowing users to setup their fsadm processes in as secure a method as possible.

The following file types are defined for fsadm:

**fsadm_exec_t**

- Set files with the fsadm_exec_t type, if you want to transition an executable to the fsadm_t domain.

**fsadm_log_t**

- Set files with the fsadm_log_t type, if you want to treat the data as fsadm log data, usually stored under the /var/log directory.

**fsadm_tmp_t**

- Set files with the fsadm_tmp_t type, if you want to store fsadm temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type fsadm_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[fsadm](https://linux.die.net/man/8/fsadm)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)