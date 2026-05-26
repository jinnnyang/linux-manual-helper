---
title: irssi_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/irssi_selinux"
---

# irssi_selinux(8) - Linux man page

## Name

irssi_selinux - Security Enhanced Linux Policy for the irssi processes

## Description

Security-Enhanced Linux secures the irssi processes via flexible mandatory access control.

The irssi processes execute with the irssi_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep irssi_t**

## Entrypoints

The irssi_t SELinux type can be entered via the "irssi_exec_t" file type. The default entrypoint paths for the irssi_t domain are the following:"

/usr/bin/irssi

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux irssi policy is very flexible allowing users to setup their irssi processes in as secure a method as possible.

The following process types are defined for irssi:

**irssi_t**

Note: **semanage permissive -a irssi_t**

can be used to make the process type irssi_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. irssi policy is extremely flexible and has several booleans that allow you to manipulate the policy and run irssi with the tightest access possible.

If you want to allow the Irssi IRC Client to connect to any port, and to bind to any unreserved port, you must turn on the irssi_use_full_network boolean.

**setsebool -P irssi_use_full_network 1**

If you want to allow the Irssi IRC Client to connect to any port, and to bind to any unreserved port, you must turn on the irssi_use_full_network boolean.

**setsebool -P irssi_use_full_network 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux irssi policy is very flexible allowing users to setup their irssi processes in as secure a method as possible.

The following file types are defined for irssi:

**irssi_etc_t**

- Set files with the irssi_etc_t type, if you want to store irssi files in the /etc directories.

**irssi_exec_t**

- Set files with the irssi_exec_t type, if you want to transition an executable to the irssi_t domain.

**irssi_home_t**

- Set files with the irssi_home_t type, if you want to store irssi files in the users home directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type irssi_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**irssi_home_t**

/home/[^/]*/.irssi(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **irssi** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWUtcqYSZ_TXHwyjHs9MFUXPlxD35-sz85Cw9eVyNjaFYrZQQ6BEepgBcTqGRuJvAJ7niWCTayhNi7qR5-XqUXfN97WW3RBNYqeLMSt0KzSBgzct2jVcONvDlb52S7QhiKPxCqGVXot8XLCOXHHLDZN7UQuoVOjP21b1OQUP3MxLSC6D0j2UVEoQfeIb73G3wTg-LSnzKY7_TAoqw-H4tHj0cWpizD8JE9_5HxyXkv9VoVAzOFJZq65DwXaWMrv1H8bVYfjvp0e4ZyDsPFM5_beJ--3phjxHgMD2CK-I8vasobIymyr7shZFz2dCimEh2R5Xybx160JeIW_Csbf_dFiMPbqgp6MqF7dOufVp1KD19OwHEfY7zUJQ-XJs9C95PLHkpujkLmbZ_wNm9gGIr_3SuJrRNlnx_8CgDizJXwI4k9fEPjt2n6ZW_IF3C3KVEZUMK40VSqtnQYEfhpsWQRK1tMuHX0nOSt-ONXMciBiYhiqbZTMIKE_wZcHsflo7jZ0JnviwbCJtTnLlHVNXfocO4hi02dRFSk44ZfSinx23QUL8vSEmLVh_-0SKhEi0rOBX6X2Tn7qaJb8Dq8auYqkJygKnC9F52ggwq83POHmkQDrtm5mGPY_mGGWRZjWFhc1BCBg4wZ9BD4JDfNY9fEAcCyZbIQ59ErLxDxQGp_880wHzjPZmFfUQFqvS-P3cK0F7uri97jpywZM4iYwT0JxY-E7afU8dfsPDevtRnvMuspjKHA5Ue3Yf0Acvy6iypT4l6muXMmg22hudNGlNaojmWXP5wvLjrQmOblQmmQza4cDHwCHPeSPP5ccK7H1pLd9w1uXhbA0YMuHLbfp4m2zx3BAiCJkrbh5kNGjngHnqum4YKaCi1E9wZqnXINnefp2fI0lwPMftuvpGKSfH8lQoK0MPW3u7mTEmdkfpnCPCBKsCrQ5FCgfEhu68F28-5XZUauVmBD8HJiSr2mHuTh4kq1qofgF8mQsWU_fZoX5PGgKwZhsCrYw24gsyGMOztNxxp6baWWoxiUP_zZeSCiXSo2qQtEANyfAln67bZfJU0cY-Qjh9sn2OX4IF_IdvvZ3GaNq-lv5ruzSNc5YaYlHJk5eUE1rKnrc4AoowbSTCGGqxG4StdYEsXJ_LFrqpbC3PxuCZrOgX2JX6dxVSpcy3RobzficA3ebBz90-iHdDyyV0nYt9RTUXIj5fVwZ08Re0x5Fz4xd2hmAi50NECLaDSSPG3xQzSRjTjVUG7l9ePpnSyMfTv74ZbIPQEMSy7nWrDuFZI_ekuWI1fKOVNTGfDDdy9HWAw13OAiMkaSKqTBqiN4qkIR4jcKqd99wnk9ESQM0GTMJRa4l0FFcJl1hIm9a-ZlSuPrblSjAIkInUJv8M8wQdKfo23O5bwX21pyNHGnCc14f5pr1i22tEx-L2se5AAUBi0nAVAJbWGP8LUvd0tGt9ZmaLARojcyjRWqzASW6lZSIWSUEinsqb7-jEjsFb7_4gYXAkGOiGZeqHRu8l0nhzs7MuQ-BM4_LI0OmRUdoI9DXxY7hkkWUk0vMwjqYHiXzip1pHKT3EVxDRpjCJAhHNbQOztFl5FyN6bncSyXfUIGsXPcaGUbgDY5KO_8hipii1eXCjLUSEjE4PTYw2H3ksVYxql47pIj7w6wVNJCC50cgu8nxsA00qTFQwZ3z3OPo1LAIAjYIrQVAFQK-hVpLTD4zjMQyiEAatPoBGzpQv14mVLP7f_8gOQOCJH0ITQvB5yP6rT2L6YuJI8by0889oniorwlIvl75f-GD7Uh73RBh1R6Q-y6OOLWnYvBG9jjOS_J6dwO0O0NczP2lBbXKm0QwXgk4RvhyI4bwv-6bFHplgI2QYR_3dqv5totbLxgMuzZi2coOG7r7wYqPPAeC16-xw_nrgLMahUpI_t1MlzaHJHgcUpNTJFJ_zG7_Es3xf5fv_7ZvB5btOmX90UrTtHw4Ehz4CcoP9psRpp1lq039WDRz0TKT5y0xi2BQOeAvhNcSvj8qTF1HgyLoEHfNRiC5JYrHSm0hr1t0ks3ABhGZUnMZYp1TWw_aoWWeF8MFR1l4dAs4cZUO4qGE765xPacSQppRVmGPPut-RHEQPFrozigWkF2NeSS2NnFhHdvY1adEaOEijD0T8AGm15W6MzEMqoUEHjZVKHwPWktxd3ioGN12N20TrMA1gho5sTfjUPSqzlLFiza_2v0-WVT-iQ5I7n-4jPLcKi6Lu5-1d1yWBIf6XkaTcXvqydYgJ5lxVHOP1f-rX_pb2fhAUbBkGitpbFoD2P78y45aaSQVNWjTbLIhPFFXzD9sRwmH2bsMfLIBxHB1AsHcCWrlLkR5hKuVAdtt7tdvSzJAnk9DwDzy35m5edYqpnWAbdjWra7nYfAf6KgjfqIkpJWb7L5uNb4iHwU-fO0Gtzf2BBwJDcw-SYVRy_c5IE-g2drcAYDGL6DZd5nyRHHUtYRfHz2B3huQdPO_bs_G9tKEFFU8WzLjHJy64Z_1m-T6_fWE2GW50jk&opi=122715837)Learn moreReplayLearn more