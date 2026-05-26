---
title: rsync_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/rsync_selinux"
---

# rsync_selinux(8) - Linux man page

## Name

rsync_selinux - Security Enhanced Linux Policy for the rsync processes

## Description

Security-Enhanced Linux secures the rsync processes via flexible mandatory access control.

The rsync processes execute with the rsync_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep rsync_t**

## Entrypoints

The rsync_t SELinux type can be entered via the "rsync_exec_t" file type. The default entrypoint paths for the rsync_t domain are the following:"

/usr/bin/rsync

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux rsync policy is very flexible allowing users to setup their rsync processes in as secure a method as possible.

The following process types are defined for rsync:

**rsync_t**

Note: **semanage permissive -a rsync_t**

can be used to make the process type rsync_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. rsync policy is extremely flexible and has several booleans that allow you to manipulate the policy and run rsync with the tightest access possible.

If you want to allow postgresql to use ssh and rsync for point-in-time recovery, you must turn on the postgresql_can_rsync boolean.

**setsebool -P postgresql_can_rsync 1**

If you want to allow rsync to export any files/directories read only, you must turn on the rsync_export_all_ro boolean.

**setsebool -P rsync_export_all_ro 1**

If you want to allow rsync servers to share nfs files systems, you must turn on the rsync_use_nfs boolean.

**setsebool -P rsync_use_nfs 1**

If you want to allow rsync servers to share cifs files systems, you must turn on the rsync_use_cifs boolean.

**setsebool -P rsync_use_cifs 1**

If you want to allow rsync to run as a client, you must turn on the rsync_client boolean.

**setsebool -P rsync_client 1**

If you want to allow postgresql to use ssh and rsync for point-in-time recovery, you must turn on the postgresql_can_rsync boolean.

**setsebool -P postgresql_can_rsync 1**

If you want to allow rsync to modify public files used for public file transfer services. Files/Directories must be labeled public_content_rw_t, you must turn on the allow_rsync_anon_write boolean.

**setsebool -P allow_rsync_anon_write 1**

If you want to allow rsync to export any files/directories read only, you must turn on the rsync_export_all_ro boolean.

**setsebool -P rsync_export_all_ro 1**

If you want to allow rsync servers to share nfs files systems, you must turn on the rsync_use_nfs boolean.

**setsebool -P rsync_use_nfs 1**

If you want to allow rsync servers to share cifs files systems, you must turn on the rsync_use_cifs boolean.

**setsebool -P rsync_use_cifs 1**

If you want to allow rsync to run as a client, you must turn on the rsync_client boolean.

**setsebool -P rsync_client 1**

## Sharing Files

If you want to share files with multiple domains (Apache, FTP, rsync, Samba), you can set a file context of public_content_t and public_content_rw_t. These context allow any of the above domains to read the content. If you want a particular domain to write to the public_content_rw_t domain, you must set the appropriate boolean.

Allow rsync servers to read the /var/rsync directory by adding the public_content_t file type to the directory and by restoring the file type.
**semanage fcontext -a -t public_content_t "/var/rsync(/.*)?"  
restorecon -F -R -v /var/rsync**
Allow rsync servers to read and write /var/tmp/incoming by adding the public_content_rw_t type to the directory and by restoring the file type. This also requires the allow_rsyncd_anon_write boolean to be set.
**semanage fcontext -a -t public_content_rw_t "/var/rsync/incoming(/.*)?"  
restorecon -F -R -v /var/rsync/incoming**

If you want to allow rsync to modify public files used for public file transfer services. Files/Directories must be labeled public_content_rw_t., you must turn on the allow_rsync_anon_write boolean.

**setsebool -P allow_rsync_anon_write 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux rsync policy is very flexible allowing users to setup their rsync processes in as secure a method as possible.

The following file types are defined for rsync:

**rsync_data_t**

- Set files with the rsync_data_t type, if you want to treat the files as rsync content.

**rsync_etc_t**

- Set files with the rsync_etc_t type, if you want to store rsync files in the /etc directories.

**rsync_exec_t**

- Set files with the rsync_exec_t type, if you want to transition an executable to the rsync_t domain.

**rsync_log_t**

- Set files with the rsync_log_t type, if you want to treat the data as rsync log data, usually stored under the /var/log directory.

**rsync_tmp_t**

- Set files with the rsync_tmp_t type, if you want to store rsync temporary files in the /tmp directories.

**rsync_var_run_t**

- Set files with the rsync_var_run_t type, if you want to store the rsync files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux rsync policy is very flexible allowing users to setup their rsync processes in as secure a method as possible.

The following port types are defined for rsync:

**rsync_port_t**
Default Defined Ports:
: tcp 873 udp 873

## Managed Files

The SELinux process type rsync_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**rsync_log_t**

/var/log/rsync.log.*

**rsync_tmp_t**

**rsync_var_run_t**

/var/run/rsyncd.lock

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

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **rsync** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)