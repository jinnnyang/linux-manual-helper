---
title: nagios_eventhandler_plugin_selinux(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/nagios_eventhandler_plugin_selinux"
---

# nagios_eventhandler_plugin_selinux(8) - Linux man page

## Name

nagios_eventhandler_plugin_selinux - Security Enhanced Linux Policy for the nagios_eventhandler_plugin processes

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEL30-QwqJ089gjZ1NMX4azQ&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ0EWejeAfIgY59joXfXPLA0u4ouzF8aVX3wODqSstW3uBxABvZ_mLbZrkxr481uEqnelhD-fPCAnp8QS_hqHUy5JnYKQ)

Security-Enhanced Linux secures the nagios_eventhandler_plugin processes via flexible mandatory access control.

The nagios_eventhandler_plugin processes execute with the nagios_eventhandler_plugin_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep nagios_eventhandler_plugin_t**

## Entrypoints

The nagios_eventhandler_plugin_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,nagios_eventhandler_plugin_exec_t,file_type" file types. The default entrypoint paths for the nagios_eventhandler_plugin_t domain are the following:"

/dev/cpu/mtrr, /usr/ **lib** (64)?/nagios/plugins/eventhandlers(/.*)?, all files on the system

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux nagios_eventhandler_plugin policy is very flexible allowing users to setup their nagios_eventhandler_plugin processes in as secure a method as possible.

The following process types are defined for nagios_eventhandler_plugin:

**nagios_eventhandler_plugin_t**

Note: **semanage permissive -a nagios_eventhandler_plugin_t**

can be used to make the process type nagios_eventhandler_plugin_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux nagios_eventhandler_plugin policy is very flexible allowing users to setup their nagios_eventhandler_plugin processes in as secure a method as possible.

The following file types are defined for nagios_eventhandler_plugin:

**nagios_eventhandler_plugin_exec_t**

- Set files with the nagios_eventhandler_plugin_exec_t type, if you want to transition an executable to the nagios_eventhandler_plugin_t domain.

**nagios_eventhandler_plugin_tmp_t**

- Set files with the nagios_eventhandler_plugin_tmp_t type, if you want to store nagios eventhandler plugin temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type nagios_eventhandler_plugin_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **nagios_eventhandler_plugin** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[nagios_selinux](https://linux.die.net/man/8/nagios_selinux)** (8), **[nagios_selinux](https://linux.die.net/man/8/nagios_selinux)** (8), **[nagios_admin_plugin_selinux](https://linux.die.net/man/8/nagios_admin_plugin_selinux)** (8), **[nagios_checkdisk_plugin_selinux](https://linux.die.net/man/8/nagios_checkdisk_plugin_selinux)** (8), **[nagios_mail_plugin_selinux](https://linux.die.net/man/8/nagios_mail_plugin_selinux)** (8), **[nagios_services_plugin_selinux](https://linux.die.net/man/8/nagios_services_plugin_selinux)** (8), **[nagios_system_plugin_selinux](https://linux.die.net/man/8/nagios_system_plugin_selinux)** (8), **[nagios_unconfined_plugin_selinux](https://linux.die.net/man/8/nagios_unconfined_plugin_selinux)** (8)