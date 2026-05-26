---
title: lsassd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/lsassd_selinux"
---

# lsassd_selinux(8) - Linux man page

## Name

lsassd_selinux - Security Enhanced Linux Policy for the lsassd processes

## Description

Security-Enhanced Linux secures the lsassd processes via flexible mandatory access control.

The lsassd processes execute with the lsassd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep lsassd_t**

## Entrypoints

The lsassd_t SELinux type can be entered via the "lsassd_exec_t,user_home_t" file types. The default entrypoint paths for the lsassd_t domain are the following:"

/usr/sbin/lsassd, /home/[^/]*/.+

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux lsassd policy is very flexible allowing users to setup their lsassd processes in as secure a method as possible.

The following process types are defined for lsassd:

**lsassd_t**

Note: **semanage permissive -a lsassd_t**

can be used to make the process type lsassd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux lsassd policy is very flexible allowing users to setup their lsassd processes in as secure a method as possible.

The following file types are defined for lsassd:

**lsassd_exec_t**

- Set files with the lsassd_exec_t type, if you want to transition an executable to the lsassd_t domain.

**lsassd_tmp_t**

- Set files with the lsassd_tmp_t type, if you want to store lsassd temporary files in the /tmp directories.

**lsassd_var_lib_t**

- Set files with the lsassd_var_lib_t type, if you want to store the lsassd files under the /var/lib directory.

**lsassd_var_run_t**

- Set files with the lsassd_var_run_t type, if you want to store the lsassd files under the /run directory.

**lsassd_var_socket_t**

- Set files with the lsassd_var_socket_t type, if you want to treat the files as lsassd var socket data.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type lsassd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**etc_runtime_t**

/[^/]+

/etc/mtab.*

/etc/blkid(/.*)?

/etc/nologin.*

/etc/smartd.conf.*

/etc/.fstab.hal..+

/etc/sysconfig/ip6?tables.save

/halt

/etc/motd

/fastboot

/poweroff

/etc/issue

/etc/cmtab

/forcefsck

/.autofsck

/.suspended

/fsckoptions

/etc/HOSTNAME

/.autorelabel

/etc/securetty

/etc/nohotplug

/etc/issue.net

/etc/killpower

/etc/ioctl.save

/etc/reader.conf

/etc/fstab.REVOKE

/etc/mtab.fuselock

/etc/network/ifstate

/etc/sysconfig/hwconf

/etc/ptal/ptal-printd-like

/etc/xorg.conf.d/00-system-setup-keyboard.conf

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

**krb5_keytab_t**

/etc/krb5.keytab

/etc/krb5kdc/kadm5.keytab

/var/kerberos/krb5kdc/kadm5.keytab

**likewise_etc_t**

/etc/likewise-open(/.*)?

**lsassd_tmp_t**

**lsassd_var_lib_t**

/var/lib/likewise-open/lsasd.err

/var/lib/likewise-open/db/sam.db

/var/lib/likewise-open/krb5ccr_lsass

/var/lib/likewise-open/db/lsass-adcache.db

/var/lib/likewise-open/db/lsass-adstate.filedb

**lsassd_var_run_t**

/var/run/lsassd.pid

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

**root_t**

/

/initrd

**security_t**

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**user_home_type**

all user home files

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **lsassd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)