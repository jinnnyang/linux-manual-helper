---
title: kpropd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/kpropd_selinux"
---

# kpropd_selinux(8) - Linux man page

## Name

kpropd_selinux - Security Enhanced Linux Policy for the kpropd processes

## Description

Security-Enhanced Linux secures the kpropd processes via flexible mandatory access control.

The kpropd processes execute with the kpropd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep kpropd_t**

## Entrypoints

The kpropd_t SELinux type can be entered via the "kpropd_exec_t" file type. The default entrypoint paths for the kpropd_t domain are the following:"

/usr/kerberos/sbin/kpropd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux kpropd policy is very flexible allowing users to setup their kpropd processes in as secure a method as possible.

The following process types are defined for kpropd:

**kpropd_t**

Note: **semanage permissive -a kpropd_t**

can be used to make the process type kpropd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux kpropd policy is very flexible allowing users to setup their kpropd processes in as secure a method as possible.

The following file types are defined for kpropd:

**kpropd_exec_t**

- Set files with the kpropd_exec_t type, if you want to transition an executable to the kpropd_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux kpropd policy is very flexible allowing users to setup their kpropd processes in as secure a method as possible.

The following port types are defined for kpropd:

**kprop_port_t**
Default Defined Ports:
: tcp 754

## Managed Files

The SELinux process type kpropd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**krb5_host_rcache_t**

/var/cache/krb5rcache(/.*)?

/var/tmp/host_0

/var/tmp/HTTP_23

**krb5kdc_lock_t**

/var/kerberos/krb5kdc/principal.*.ok

/var/kerberos/krb5kdc/from_master.*

**krb5kdc_principal_t**

/etc/krb5kdc/principal.*

/var/kerberos/krb5kdc/principal.*

/usr/local/var/krb5kdc/principal.*

**krb5kdc_tmp_t**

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

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[kpropd](https://linux.die.net/man/8/kpropd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)