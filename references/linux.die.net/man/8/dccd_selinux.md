---
title: dccd_selinux(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/dccd_selinux"
---

# dccd_selinux(8) - Linux man page

## Name

dccd_selinux - Security Enhanced Linux Policy for the dccd processes

## Description

Security-Enhanced Linux secures the dccd processes via flexible mandatory access control.

The dccd processes execute with the dccd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep dccd_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGelFW6JasYKKU4zOm40vB4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

The dccd_t SELinux type can be entered via the "dccd_exec_t" file type. The default entrypoint paths for the dccd_t domain are the following:"

/usr/libexec/dcc/dccd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux dccd policy is very flexible allowing users to setup their dccd processes in as secure a method as possible.

The following process types are defined for dccd:

**dccm_t, dcc_client_t, dcc_dbclean_t, dccifd_t, dccd_t**

Note: **semanage permissive -a dccd_t**

can be used to make the process type dccd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux dccd policy is very flexible allowing users to setup their dccd processes in as secure a method as possible.

The following file types are defined for dccd:

**dccd_exec_t**

- Set files with the dccd_exec_t type, if you want to transition an executable to the dccd_t domain.

**dccd_tmp_t**

- Set files with the dccd_tmp_t type, if you want to store dccd temporary files in the /tmp directories.

**dccd_var_run_t**

- Set files with the dccd_var_run_t type, if you want to store the dccd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux dccd policy is very flexible allowing users to setup their dccd processes in as secure a method as possible.

The following port types are defined for dccd:

**dcc_port_t**
Default Defined Ports:
: udp 6276,6277

**dccm_port_t**
Default Defined Ports:
: tcp 5679 udp 5679

## Managed Files

The SELinux process type dccd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**dcc_client_map_t**

/etc/dcc/map

/var/dcc/map

/var/lib/dcc/map

/var/run/dcc/map

**dcc_var_t**

/etc/dcc(/.*)?

/var/dcc(/.*)?

/var/lib/dcc(/.*)?

**dccd_tmp_t**

**dccd_var_run_t**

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

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **dccd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[dcc_client_selinux](https://linux.die.net/man/8/dcc_client_selinux)** (8), **[dcc_dbclean_selinux](https://linux.die.net/man/8/dcc_dbclean_selinux)** (8), **[dccifd_selinux](https://linux.die.net/man/8/dccifd_selinux)** (8), **[dccm_selinux](https://linux.die.net/man/8/dccm_selinux)** (8)