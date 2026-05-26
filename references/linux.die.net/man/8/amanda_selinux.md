---
title: amanda_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/amanda_selinux"
---

# amanda_selinux(8) - Linux man page

## Name

amanda_selinux - Security Enhanced Linux Policy for the amanda processes

## Description

Security-Enhanced Linux secures the amanda processes via flexible mandatory access control.

The amanda processes execute with the amanda_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep amanda_t**

## Entrypoints

The amanda_t SELinux type can be entered via the "amanda_exec_t,amanda_inetd_exec_t" file types. The default entrypoint paths for the amanda_t domain are the following:"

/usr/ **lib** (64)?/amanda/.+, /usr/ **lib** (64)?/amanda/amandad, /usr/ **lib** (64)?/amanda/amindexd, /usr/ **lib** (64)?/amanda/amidxtaped

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux amanda policy is very flexible allowing users to setup their amanda processes in as secure a method as possible.

The following process types are defined for amanda:

**amanda_t, amanda_recover_t**

Note: **semanage permissive -a amanda_t**

can be used to make the process type amanda_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux amanda policy is very flexible allowing users to setup their amanda processes in as secure a method as possible.

The following file types are defined for amanda:

**amanda_amandates_t**

- Set files with the amanda_amandates_t type, if you want to treat the files as amanda amandates data.

**amanda_config_t**

- Set files with the amanda_config_t type, if you want to treat the files as amanda configuration data, usually stored under the /etc directory.

**amanda_data_t**

- Set files with the amanda_data_t type, if you want to treat the files as amanda content.

**amanda_dumpdates_t**

- Set files with the amanda_dumpdates_t type, if you want to treat the files as amanda dumpdates data.

**amanda_exec_t**

- Set files with the amanda_exec_t type, if you want to transition an executable to the amanda_t domain.

**amanda_gnutarlists_t**

- Set files with the amanda_gnutarlists_t type, if you want to treat the files as amanda gnutarlists data.

**amanda_inetd_exec_t**

- Set files with the amanda_inetd_exec_t type, if you want to transition an executable to the amanda_inetd_t domain.

**amanda_log_t**

- Set files with the amanda_log_t type, if you want to treat the data as amanda log data, usually stored under the /var/log directory.

**amanda_recover_dir_t**

- Set files with the amanda_recover_dir_t type, if you want to treat the files as amanda recover dir data.

**amanda_recover_exec_t**

- Set files with the amanda_recover_exec_t type, if you want to transition an executable to the amanda_recover_t domain.

**amanda_tmp_t**

- Set files with the amanda_tmp_t type, if you want to store amanda temporary files in the /tmp directories.

**amanda_usr_lib_t**

- Set files with the amanda_usr_lib_t type, if you want to treat the files as amanda usr lib data.

**amanda_var_lib_t**

- Set files with the amanda_var_lib_t type, if you want to store the amanda files under the /var/lib directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux amanda policy is very flexible allowing users to setup their amanda processes in as secure a method as possible.

The following port types are defined for amanda:

**amanda_port_t**
Default Defined Ports:
: tcp 10080-10083 udp 10080-10082

## Managed Files

The SELinux process type amanda_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**amanda_amandates_t**

/etc/amandates

**amanda_data_t**

/etc/amanda/.*/index(/.*)?

/etc/amanda/.*/tapelist(/.*)?

/var/lib/amanda/[^/]+(/.*)?

**amanda_dumpdates_t**

/etc/dumpdates

**amanda_gnutarlists_t**

/var/lib/amanda/gnutar-lists(/.*)?

**amanda_log_t**

/var/log/amanda(/.*)?

/var/lib/amanda/[^/]*/log(/.*)?

**amanda_tmp_t**

/tmp/amanda(/.*)?

**amanda_var_lib_t**

/var/lib/amanda/[^/]+/index(/.*)?

/var/lib/amanda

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

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[amanda](https://linux.die.net/man/8/amanda)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[amanda_recover_selinux](https://linux.die.net/man/8/amanda_recover_selinux)** (8)