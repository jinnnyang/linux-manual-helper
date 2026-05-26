---
title: nx_server_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/nx_server_selinux"
---

# nx_server_selinux(8) - Linux man page

## Name

nx_server_r - **nx_server user role** - Security Enhanced Linux Policy

## Description

SELinux supports Roles Based Access Control (RBAC), some Linux roles are login roles, while other roles need to be transition into.

*Note:* Examples in this man page will use the **staff_u** SELinux user.

Non login roles are usually used for administrative tasks. For example, tasks that require root privileges. Roles control which types a user can run processes with. Roles often have default types assigned to them.

The default type for the nx_server_r role is nx_server_t.

The **newrole** program to transition directly to this role.

**newrole -r nx_server_r -t nx_server_t**

**sudo** is the preferred method to do transition from one role to another. You setup sudo to transition to nx_server_r by adding a similar line to the /etc/sudoers file.

USERNAME ALL=(ALL) ROLE=nx_server_r TYPE=nx_server_t COMMAND

sudo will run COMMAND as staff_u:nx_server_r:nx_server_t:LEVEL

When using a a non login role, you need to setup SELinux so that your SELinux user can reach nx_server_r role.

Execute the following to see all of the assigned SELinux roles:

**semanage user -l**

You need to add nx_server_r to the staff_u user. You could setup the staff_u user to be able to use the nx_server_r role with a command like:

**$ semanage user -m -R 'staff_r system_r nx_server_r'**

**staff_u**

## Managed Files

The SELinux process type nx_server_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**nx_server_home_ssh_t**

/opt/NX/home/nx/.ssh(/.*)?

/usr/NX/home/nx/.ssh(/.*)?

/var/lib/nxserver/home/.ssh(/.*)?

**nx_server_tmp_t**

**nx_server_var_lib_t**

/opt/NX/home(/.*)?

/usr/NX/home(/.*)?

/var/lib/nxserver(/.*)?

**nx_server_var_run_t**

/opt/NX/var(/.*)?

**ssh_home_t**

/root/.ssh(/.*)?

/var/lib/ ***gitolite** (3)* ?/.ssh(/.*)?

/var/lib/openshift/[^/]+/.ssh(/.*)?

/var/lib/amanda/.ssh(/.*)?

/var/lib/stickshift/[^/]+/.ssh(/.*)?

/root/.shosts

/home/[^/]*/.ssh(/.*)?

/home/[^/]*/.shosts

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

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***nx_server** (8)* , ***[semanage](https://linux.die.net/man/8/semanage)** (8)* , ***[restorecon](https://linux.die.net/man/8/restorecon)** (8)* , ***[chcon](https://linux.die.net/man/1/chcon)** (1)* , ***sepolicy** (8)*