---
title: varnishd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/varnishd_selinux"
---

# varnishd_selinux(8) - Linux man page

## Name

varnishd_selinux - Security Enhanced Linux Policy for the varnishd processes

## Description

Security-Enhanced Linux secures the varnishd processes via flexible mandatory access control.

The varnishd processes execute with the varnishd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep varnishd_t**

## Entrypoints

The varnishd_t SELinux type can be entered via the "varnishd_exec_t" file type. The default entrypoint paths for the varnishd_t domain are the following:"

/usr/sbin/varnishd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux varnishd policy is very flexible allowing users to setup their varnishd processes in as secure a method as possible.

The following process types are defined for varnishd:

**varnishd_t, varnishlog_t**

Note: **semanage permissive -a varnishd_t**

can be used to make the process type varnishd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. varnishd policy is extremely flexible and has several booleans that allow you to manipulate the policy and run varnishd with the tightest access possible.

If you want to allow varnishd to connect to all ports, not just HTTP, you must turn on the varnishd_connect_any boolean.

**setsebool -P varnishd_connect_any 1**

If you want to allow varnishd to connect to all ports, not just HTTP, you must turn on the varnishd_connect_any boolean.

**setsebool -P varnishd_connect_any 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux varnishd policy is very flexible allowing users to setup their varnishd processes in as secure a method as possible.

The following file types are defined for varnishd:

**varnishd_etc_t**

- Set files with the varnishd_etc_t type, if you want to store varnishd files in the /etc directories.

**varnishd_exec_t**

- Set files with the varnishd_exec_t type, if you want to transition an executable to the varnishd_t domain.

**varnishd_initrc_exec_t**

- Set files with the varnishd_initrc_exec_t type, if you want to transition an executable to the varnishd_initrc_t domain.

**varnishd_tmp_t**

- Set files with the varnishd_tmp_t type, if you want to store varnishd temporary files in the /tmp directories.

**varnishd_var_lib_t**

- Set files with the varnishd_var_lib_t type, if you want to store the varnishd files under the /var/lib directory.

**varnishd_var_run_t**

- Set files with the varnishd_var_run_t type, if you want to store the varnishd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux varnishd policy is very flexible allowing users to setup their varnishd processes in as secure a method as possible.

The following port types are defined for varnishd:

**varnishd_port_t**
Default Defined Ports:
: tcp 6081,6082

## Managed Files

The SELinux process type varnishd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**varnishd_tmp_t**

**varnishd_var_lib_t**

/var/lib/varnish(/.*)?

**varnishd_var_run_t**

/var/run/varnish.pid

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **varnishd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[varnishlog_selinux](https://linux.die.net/man/8/varnishlog_selinux)** (8)