---
title: policykit_selinux(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/policykit_selinux"
---

# policykit_selinux(8) - Linux man page

## Name

policykit_selinux - Security Enhanced Linux Policy for the policykit processes

## Description

Security-Enhanced Linux secures the policykit processes via flexible mandatory access control.

The policykit processes execute with the policykit_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep policykit_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPglex7NZmL3PFILw85h9ec&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTkJzCNLqGJR0XmopfWFPRG6SfY1soBD-NgKEHLb8l-2eQ6Sw-QC-XB33AbmwpAAS8qHpB_t3VtOCJ9BBkV0pIp7PgdvA)

The policykit_t SELinux type can be entered via the "policykit_exec_t" file type. The default entrypoint paths for the policykit_t domain are the following:"

/usr/libexec/polkitd.*, /usr/libexec/polkit-1/polkitd.*, /usr/lib/policykit/polkitd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux policykit policy is very flexible allowing users to setup their policykit processes in as secure a method as possible.

The following process types are defined for policykit:

**policykit_grant_t, policykit_auth_t, policykit_t, policykit_resolve_t**

Note: **semanage permissive -a policykit_t**

can be used to make the process type policykit_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux policykit policy is very flexible allowing users to setup their policykit processes in as secure a method as possible.

The following file types are defined for policykit:

**policykit_auth_exec_t**

- Set files with the policykit_auth_exec_t type, if you want to transition an executable to the policykit_auth_t domain.

**policykit_exec_t**

- Set files with the policykit_exec_t type, if you want to transition an executable to the policykit_t domain.

**policykit_grant_exec_t**

- Set files with the policykit_grant_exec_t type, if you want to transition an executable to the policykit_grant_t domain.

**policykit_reload_t**

- Set files with the policykit_reload_t type, if you want to treat the files as policykit reload data.

**policykit_resolve_exec_t**

- Set files with the policykit_resolve_exec_t type, if you want to transition an executable to the policykit_resolve_t domain.

**policykit_tmp_t**

- Set files with the policykit_tmp_t type, if you want to store policykit temporary files in the /tmp directories.

**policykit_var_lib_t**

- Set files with the policykit_var_lib_t type, if you want to store the policykit files under the /var/lib directory.

**policykit_var_run_t**

- Set files with the policykit_var_run_t type, if you want to store the policykit files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type policykit_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**policykit_reload_t**

/var/lib/misc/PolicyKit.reload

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **policykit** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[policykit_auth_selinux](https://linux.die.net/man/8/policykit_auth_selinux)** (8), **[policykit_grant_selinux](https://linux.die.net/man/8/policykit_grant_selinux)** (8), **[policykit_resolve_selinux](https://linux.die.net/man/8/policykit_resolve_selinux)** (8)