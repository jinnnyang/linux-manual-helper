---
title: policykit_auth_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/policykit_auth_selinux"
---

# policykit_auth_selinux(8) - Linux man page

## Name

policykit_auth_selinux - Security Enhanced Linux Policy for the policykit_auth processes

## Description

Security-Enhanced Linux secures the policykit_auth processes via flexible mandatory access control.

The policykit_auth processes execute with the policykit_auth_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep policykit_auth_t**

## Entrypoints

The policykit_auth_t SELinux type can be entered via the "policykit_auth_exec_t" file type. The default entrypoint paths for the policykit_auth_t domain are the following:"

/usr/libexec/polkit-read-auth-helper, /usr/lib/policykit/polkit-read-auth-helper, /usr/libexec/polkit-1/polkit-agent-helper-1

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux policykit_auth policy is very flexible allowing users to setup their policykit_auth processes in as secure a method as possible.

The following process types are defined for policykit_auth:

**policykit_auth_t**

Note: **semanage permissive -a policykit_auth_t**

can be used to make the process type policykit_auth_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux policykit_auth policy is very flexible allowing users to setup their policykit_auth processes in as secure a method as possible.

The following file types are defined for policykit_auth:

**policykit_auth_exec_t**

- Set files with the policykit_auth_exec_t type, if you want to transition an executable to the policykit_auth_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type policykit_auth_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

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

**pcscd_var_run_t**

/var/run/pcscd.events(/.*)?

/var/run/pcscd.pid

/var/run/pcscd.pub

/var/run/pcscd.comm

**policykit_reload_t**

/var/lib/misc/PolicyKit.reload

**policykit_tmp_t**

**policykit_var_lib_t**

/var/lib/polkit-1(/.*)?

/var/lib/PolicyKit(/.*)?

/var/lib/PolicyKit-public(/.*)?

**policykit_var_run_t**

/var/run/PolicyKit(/.*)?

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

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **policykit_auth** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[policykit_selinux](https://linux.die.net/man/8/policykit_selinux)** (8), **[policykit_selinux](https://linux.die.net/man/8/policykit_selinux)** (8), **[policykit_grant_selinux](https://linux.die.net/man/8/policykit_grant_selinux)** (8), **[policykit_resolve_selinux](https://linux.die.net/man/8/policykit_resolve_selinux)** (8)