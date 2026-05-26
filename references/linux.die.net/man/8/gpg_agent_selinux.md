---
title: gpg_agent_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/gpg_agent_selinux"
---

# gpg_agent_selinux(8) - Linux man page

## Name

gpg_agent_selinux - Security Enhanced Linux Policy for the gpg_agent processes

## Description

Security-Enhanced Linux secures the gpg_agent processes via flexible mandatory access control.

The gpg_agent processes execute with the gpg_agent_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep gpg_agent_t**

## Entrypoints

The gpg_agent_t SELinux type can be entered via the "gpg_agent_exec_t" file type. The default entrypoint paths for the gpg_agent_t domain are the following:"

/usr/bin/gpg-agent

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux gpg_agent policy is very flexible allowing users to setup their gpg_agent processes in as secure a method as possible.

The following process types are defined for gpg_agent:

**gpg_agent_t**

Note: **semanage permissive -a gpg_agent_t**

can be used to make the process type gpg_agent_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. gpg_agent policy is extremely flexible and has several booleans that allow you to manipulate the policy and run gpg_agent with the tightest access possible.

If you want to allow usage of the gpg-agent --write-env-file option. This also allows gpg-agent to manage user files, you must turn on the gpg_agent_env_file boolean.

**setsebool -P gpg_agent_env_file 1**

If you want to allow usage of the gpg-agent --write-env-file option. This also allows gpg-agent to manage user files, you must turn on the gpg_agent_env_file boolean.

**setsebool -P gpg_agent_env_file 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux gpg_agent policy is very flexible allowing users to setup their gpg_agent processes in as secure a method as possible.

The following file types are defined for gpg_agent:

**gpg_agent_exec_t**

- Set files with the gpg_agent_exec_t type, if you want to transition an executable to the gpg_agent_t domain.

**gpg_agent_tmp_t**

- Set files with the gpg_agent_tmp_t type, if you want to store gpg agent temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type gpg_agent_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**gpg_agent_tmp_t**

**gpg_secret_t**

/root/.gnupg(/.+)?

/home/[^/]*/.gnupg(/.+)?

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

**nfs_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **gpg_agent** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[gpg_selinux](https://linux.die.net/man/8/gpg_selinux)** (8), **[gpg_selinux](https://linux.die.net/man/8/gpg_selinux)** (8), **[gpg_helper_selinux](https://linux.die.net/man/8/gpg_helper_selinux)** (8)