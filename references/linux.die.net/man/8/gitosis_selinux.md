---
title: gitosis_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/gitosis_selinux"
---

# gitosis_selinux(8) - Linux man page

## Name

gitosis_selinux - Security Enhanced Linux Policy for the gitosis processes

## Description

Security-Enhanced Linux secures the gitosis processes via flexible mandatory access control.

The gitosis processes execute with the gitosis_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep gitosis_t**

## Entrypoints

The gitosis_t SELinux type can be entered via the "gitosis_exec_t" file type. The default entrypoint paths for the gitosis_t domain are the following:"

/usr/bin/gitosis-serve, /usr/bin/gl-auth-command

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux gitosis policy is very flexible allowing users to setup their gitosis processes in as secure a method as possible.

The following process types are defined for gitosis:

**gitosis_t**

Note: **semanage permissive -a gitosis_t**

can be used to make the process type gitosis_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. gitosis policy is extremely flexible and has several booleans that allow you to manipulate the policy and run gitosis with the tightest access possible.

If you want to allow cgit to access gitosis files, you must turn on the git_cgit_read_gitosis_content boolean.

**setsebool -P git_cgit_read_gitosis_content 1**

If you want to allow cgit to access gitosis files, you must turn on the git_cgit_read_gitosis_content boolean.

**setsebool -P git_cgit_read_gitosis_content 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux gitosis policy is very flexible allowing users to setup their gitosis processes in as secure a method as possible.

The following file types are defined for gitosis:

**gitosis_exec_t**

- Set files with the gitosis_exec_t type, if you want to transition an executable to the gitosis_t domain.

**gitosis_var_lib_t**

- Set files with the gitosis_var_lib_t type, if you want to store the gitosis files under the /var/lib directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type gitosis_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**gitosis_var_lib_t**

/var/lib/gitosis(/.*)?

/var/lib/ **gitolite** (3)?(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **gitosis** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)

## Referenced By

**[git_shell_selinux](https://linux.die.net/man/8/git_shell_selinux)** (8)