---
title: gssd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/gssd_selinux"
---

# gssd_selinux(8) - Linux man page

## Name

gssd_selinux - Security Enhanced Linux Policy for the gssd processes

## Description

Security-Enhanced Linux secures the gssd processes via flexible mandatory access control.

The gssd processes execute with the gssd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep gssd_t**

## Entrypoints

The gssd_t SELinux type can be entered via the "gssd_exec_t" file type. The default entrypoint paths for the gssd_t domain are the following:"

/usr/sbin/rpc.gssd, /usr/sbin/rpc.svcgssd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux gssd policy is very flexible allowing users to setup their gssd processes in as secure a method as possible.

The following process types are defined for gssd:

**gssd_t**

Note: **semanage permissive -a gssd_t**

can be used to make the process type gssd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. gssd policy is extremely flexible and has several booleans that allow you to manipulate the policy and run gssd with the tightest access possible.

If you want to allow gssd to read temp directory. For access to kerberos tgt, you must turn on the allow_gssd_read_tmp boolean.

**setsebool -P allow_gssd_read_tmp 1**

If you want to allow gssd to read temp directory. For access to kerberos tgt, you must turn on the allow_gssd_read_tmp boolean.

**setsebool -P allow_gssd_read_tmp 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux gssd policy is very flexible allowing users to setup their gssd processes in as secure a method as possible.

The following file types are defined for gssd:

**gssd_exec_t**

- Set files with the gssd_exec_t type, if you want to transition an executable to the gssd_t domain.

**gssd_keytab_t**

- Set files with the gssd_keytab_t type, if you want to treat the files as kerberos keytab files.

**gssd_tmp_t**

- Set files with the gssd_tmp_t type, if you want to store gssd temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type gssd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**auth_cache_t**

/var/cache/coolkey(/.*)?

**gssd_tmp_t**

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

**user_tmp_t**

/tmp/gconfd-.*

**var_lib_nfs_t**

/var/lib/nfs(/.*)?

**xdm_tmp_t**

/tmp/.X11-unix(/.*)?

/tmp/.ICE-unix(/.*)?

/tmp/.X0-lock

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[gssd](https://linux.die.net/man/8/gssd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)