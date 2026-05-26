---
title: wine_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/wine_selinux"
---

# wine_selinux(8) - Linux man page

## Name

wine_selinux - Security Enhanced Linux Policy for the wine processes

## Description

Security-Enhanced Linux secures the wine processes via flexible mandatory access control.

The wine processes execute with the wine_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep wine_t**

## Entrypoints

The wine_t SELinux type can be entered via the "mtrr_device_t,wine_exec_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type" file types. The default entrypoint paths for the wine_t domain are the following:"

/dev/cpu/mtrr, /usr/bin/wine.*, /opt/google/picasa(/.*)?/bin/wdi, /opt/google/picasa(/.*)?/bin/wine.*, /opt/google/picasa(/.*)?/bin/msiexec, /opt/google/picasa(/.*)?/bin/notepad, /opt/google/picasa(/.*)?/bin/progman, /opt/google/picasa(/.*)?/bin/regedit, /opt/google/picasa(/.*)?/bin/regsvr32, /opt/google/picasa(/.*)?/Picasa3/.*exe, /opt/google/picasa(/.*)?/bin/uninstaller, /opt/cxoffice/bin/wine.*, /opt/picasa/wine/bin/wine.*, /usr/bin/msiexec, /usr/bin/notepad, /usr/bin/regedit, /usr/bin/regsvr32, /usr/bin/uninstaller, /home/[^/]*/cxoffice/bin/wine.+, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux wine policy is very flexible allowing users to setup their wine processes in as secure a method as possible.

The following process types are defined for wine:

**wine_t**

Note: **semanage permissive -a wine_t**

can be used to make the process type wine_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. wine policy is extremely flexible and has several booleans that allow you to manipulate the policy and run wine with the tightest access possible.

If you want to ignore wine mmap_zero errors, you must turn on the wine_mmap_zero_ignore boolean.

**setsebool -P wine_mmap_zero_ignore 1**

If you want to ignore wine mmap_zero errors, you must turn on the wine_mmap_zero_ignore boolean.

**setsebool -P wine_mmap_zero_ignore 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux wine policy is very flexible allowing users to setup their wine processes in as secure a method as possible.

The following file types are defined for wine:

**wine_exec_t**

- Set files with the wine_exec_t type, if you want to transition an executable to the wine_t domain.

**wine_tmp_t**

- Set files with the wine_tmp_t type, if you want to store wine temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type wine_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **wine** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)