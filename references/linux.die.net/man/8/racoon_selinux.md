---
title: racoon_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/racoon_selinux"
---

# racoon_selinux(8) - Linux man page

## Name

racoon_selinux - Security Enhanced Linux Policy for the racoon processes

## Description

Security-Enhanced Linux secures the racoon processes via flexible mandatory access control.

The racoon processes execute with the racoon_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep racoon_t**

## Entrypoints

The racoon_t SELinux type can be entered via the "racoon_exec_t" file type. The default entrypoint paths for the racoon_t domain are the following:"

/usr/sbin/racoon

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux racoon policy is very flexible allowing users to setup their racoon processes in as secure a method as possible.

The following process types are defined for racoon:

**racoon_t**

Note: **semanage permissive -a racoon_t**

can be used to make the process type racoon_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. racoon policy is extremely flexible and has several booleans that allow you to manipulate the policy and run racoon with the tightest access possible.

If you want to allow racoon to read shadow, you must turn on the racoon_read_shadow boolean.

**setsebool -P racoon_read_shadow 1**

If you want to allow racoon to read shadow, you must turn on the racoon_read_shadow boolean.

**setsebool -P racoon_read_shadow 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux racoon policy is very flexible allowing users to setup their racoon processes in as secure a method as possible.

The following file types are defined for racoon:

**racoon_exec_t**

- Set files with the racoon_exec_t type, if you want to transition an executable to the racoon_t domain.

**racoon_tmp_t**

- Set files with the racoon_tmp_t type, if you want to store racoon temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type racoon_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

**initrc_tmp_t**

**ipsec_var_run_t**

/var/racoon(/.*)?

/var/run/pluto(/.*)?

/var/run/racoon.pid

**krb5_host_rcache_t**

/var/cache/krb5rcache(/.*)?

/var/tmp/host_0

/var/tmp/HTTP_23

**lastlog_t**

/var/log/lastlog.*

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

**racoon_tmp_t**

**root_t**

/

/initrd

**security_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[racoon](https://linux.die.net/man/8/racoon)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)