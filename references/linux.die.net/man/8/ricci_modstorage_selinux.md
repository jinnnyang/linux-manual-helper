---
title: ricci_modstorage_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/ricci_modstorage_selinux"
---

# ricci_modstorage_selinux(8) - Linux man page

## Name

ricci_modstorage_selinux - Security Enhanced Linux Policy for the ricci_modstorage processes

## Description

Security-Enhanced Linux secures the ricci_modstorage processes via flexible mandatory access control.

The ricci_modstorage processes execute with the ricci_modstorage_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep ricci_modstorage_t**

## Entrypoints

The ricci_modstorage_t SELinux type can be entered via the "ricci_modstorage_exec_t" file type. The default entrypoint paths for the ricci_modstorage_t domain are the following:"

/usr/libexec/ricci-modstorage

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux ricci_modstorage policy is very flexible allowing users to setup their ricci_modstorage processes in as secure a method as possible.

The following process types are defined for ricci_modstorage:

**ricci_modstorage_t**

Note: **semanage permissive -a ricci_modstorage_t**

can be used to make the process type ricci_modstorage_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux ricci_modstorage policy is very flexible allowing users to setup their ricci_modstorage processes in as secure a method as possible.

The following file types are defined for ricci_modstorage:

**ricci_modstorage_exec_t**

- Set files with the ricci_modstorage_exec_t type, if you want to transition an executable to the ricci_modstorage_t domain.

**ricci_modstorage_lock_t**

- Set files with the ricci_modstorage_lock_t type, if you want to treat the files as ricci modstorage lock data, stored under the /var/lock directory

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type ricci_modstorage_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**default_t**

/.*

**etc_t**

/etc/.*

/var/db/.*.db

/usr/etc(/.*)?

/var/ftp/etc(/.*)?

/usr/local/etc(/.*)?

/var/lib/openshift/.limits.d(/.*)?

/var/lib/openshift/.openshift-proxy.d(/.*)?

/var/lib/openshift/.stickshift-proxy.d(/.*)?

/var/lib/stickshift/.limits.d(/.*)?

/var/lib/stickshift/.stickshift-proxy.d(/.*)?

/var/named/chroot/etc(/.*)?

/etc/ipsec.d/examples(/.*)?

/var/spool/postfix/etc(/.*)?

/etc

/etc/localtime

/etc/cups/client.conf

**initrc_tmp_t**

**lvm_etc_t**

/etc/lvm(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **ricci_modstorage** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[ricci_selinux](https://linux.die.net/man/8/ricci_selinux)** (8), **[ricci_selinux](https://linux.die.net/man/8/ricci_selinux)** (8), **[ricci_modcluster_selinux](https://linux.die.net/man/8/ricci_modcluster_selinux)** (8), **[ricci_modclusterd_selinux](https://linux.die.net/man/8/ricci_modclusterd_selinux)** (8), **[ricci_modlog_selinux](https://linux.die.net/man/8/ricci_modlog_selinux)** (8), **[ricci_modrpm_selinux](https://linux.die.net/man/8/ricci_modrpm_selinux)** (8), **[ricci_modservice_selinux](https://linux.die.net/man/8/ricci_modservice_selinux)** (8)