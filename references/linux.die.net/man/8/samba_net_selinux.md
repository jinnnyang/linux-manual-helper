---
title: samba_net_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/samba_net_selinux"
---

# samba_net_selinux(8) - Linux man page

## Name

samba_net_selinux - Security Enhanced Linux Policy for the samba_net processes

## Description

Security-Enhanced Linux secures the samba_net processes via flexible mandatory access control.

The samba_net processes execute with the samba_net_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep samba_net_t**

## Entrypoints

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXOBEkFrTnohNQhh4chYYhikDNJir_YlWxtJM0MXrb9mQ09JC5B7KksPrUye32BtSKGo-SSJU9Wyj1c7lkCdh-5m3boEauI-b_0O4PrImVIExpsiExH7P8bPt7aSFK5dBfEjg6XMr17leGw69MMXcXDH7sU1I1-Fkw4BD9-3XKXBSjQTUYqy-SvIhDym-FIu5K224CyYGAnqeYXe6-UJ8IzwADAjUnzYAplSRSMBz2UolScLJlv7OrbrhOj-VSlo9eCFvV0nOKPSHBiU_AhIADH_hUHnicPQAS1iHRvt_mUZELtvi_p_Wq0iHtgqi_ZVoNLCX1pksbjCITeoSH_gZqOQ09VgoJDbjW9XAh0Yf1SpHy2Xn2UhOl1AGbFiNZFJG2ZzAYGJn4jeNKcE1zEp2xNL7FwLuC0dKE8uSuxO_pCMnEgLz46vMnt2CUH0_k55yVh0AlOdedyJVPdAWxr6TJwN8Jq05Xofcd6lp0prWtx6SKTmeVjGA_eWFKiRrhzNHxveWIbPH5OXXmCfxgBIncxablzH6upsLiNaggq08SiShkT21BmUDBFjYl-JCNwcMzaHJxMUebxINoXaGIDelUFMdEaGb2wfNcpNT7BSE1AnATgf5gJURyHqnBsTvoJ-tvPiIoZv5weRRgZOl-78CZhBs8OcK7kAu8uTsHC0gT_2zI08wpchG5y4-rggMZCFab2dX2b8BfHIPucb3Z5dlDeDLoHuCuEz4tMlMKJFm7xXFiTuN_VV--OgT-a0hUeXTiRqYYP2JCzKzvEh54f7E2i-ebxCpGCdAhUR5joQksl1sR0qxR3mikI4lpXteP79UnVFZxFVQmRilFmE0bQ_9zYPRXhGAGrQljWC9aswzGEubkiXh9VZqEVY3c6UTFCcWYbJCqTXFaEEl03gv9PgYITTx9tmkXoySeApkCunsuISgeYrgMyKg05vKSvTgilgBRHnK7I-cls1Efpgs8955eIPxIBwdpnncFrPb3TI2VVq-uODonXl8VPimNhc15YvsK0Xnqu4jqFeIOC3CTcyZuEolEtSAe1naBS656btZ-iKjVODsjdpXfJt1RA-AeRqg1_SOc25lFIQm6W3e9PNuCgGLpoAdVsbkLNsLhbBZn8vg82BtfuTJDCFRHxF1aW68kq5OolELvWUS1TXPDQyx_XaI-TJnVqFHIUtV8rkzWK4KfxZixIyEpgnXKBweAMbvEBhtt2WqTFnQcTETZsCFy-UuG_qZxGOD1xYJEDKf3JBcvHQG4gWazMZbmY64DWc5ImHDefSlDb3S234Verx7fqykvYLuDktQAtRdO88avYTWE20bdBwqulJO2xCM1xIOEUW2cr2rP7Juwmvc00bLFH7MH4zOREeZErjjlnk4QYAsSAEVKZ68JlDr-JwUkv7yhNzkKfm105qpG5LVYZ1FdKVGX7-ikQx-lF0_vh3h3pQ5FEpQBLTXe2iwKwSUthcOFl76LzSLsvs5PEBRk08W5lVxZlChG-seymFp8nQK9Qt8cg-LbXG04TS_yb_qO9RU9D0k9UM8mSSViwnxgX8qdDO_ZuvPNPkgYWDoiWPXmrplaXmOGSVXYidAfLYOlIpBbBFzH-uMh_hrMceG9jvPOa8rIFpY8G2leWEOENTdWzkpKdz1FNX-fj3P_7WCL52jkZVxyLCFkjvb89SXdfBRz2ipbeYpIwJhFTt_8PF6-ReS0piGO672b_Xm2VEjckOWK6-hZYT1EYWxzIEO-gr7U7NOXd-6kAoBzAidrhFRf6uG68XzTd8rer6PCK88bU1Elz3WH2HLxfnghVZcCJDSsI-3G8xzRrOwkqo5daPM4IPYHwSJzscVj9tN6_5TZEwLm8iLFCycWUKDkmpm2YsPnIoIYBJXJXHXdrw2v-LpIBdYhJgDGC2nfdP9ncYja7oroGLvqggivkRnxMJ5zzEmYqID47QftR6dmXTXDuugxR0ScG15MSdf3R996YlPHJfDbeWIVIJE-TZoRbrgmhJ4teUCc5raPyzUVnaheA8-kWQYL8kXCDF0AE6OvgEV-dWUx3_M0XqOqFDU3T5224_On-_MquFTc-12Rckz54TIF5DummGY7zX9DeZZZlVgPN42A_B7ZuqORSzbq0NmpWJ1-cZYh5peJGdLl9rvqnPKKdKCIlD5uHqBvwCStTTO8OPj1nbhphtHvdOYpD7IpKsPOb44nl7kC4FO4Mrf7b466Pzkbj-bgTeeexA33ba7LLT2EFX_1Dn3pNp4WZ1yV77tespvytKTJoMmfhfnJmnTcd50zpfFqaF50YtvFTcETjAnoiEUO5MSK2E87viYgvY5jkWf7th8BF65-X1RUvmltBpoA_-AmBA2gJ-ru3HLuJWy2g40Pb6aK4HnPPgu2n7Am8GehCXPKHsBRlQV9vs99_orLKFl716wHX8-bA0LztkZye3A1bGe2x_SOY6AY3BbG8rFPw-knljqGIip6LJLzzrhVJOsYP_QQM1kmvvua7cT8Vx7BI3RVxvm3DOSgqfiRZN5Dwg7-GiWzIPxOBi2zof_EKMVkPwye_CUPBiEfR3LDsQgA8k0z4HuAV&opi=122715837)Learn moreReplayLearn more

The samba_net_t SELinux type can be entered via the "samba_net_exec_t" file type. The default entrypoint paths for the samba_net_t domain are the following:"

/usr/bin/net

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux samba_net policy is very flexible allowing users to setup their samba_net processes in as secure a method as possible.

The following process types are defined for samba_net:

**samba_net_t**

Note: **semanage permissive -a samba_net_t**

can be used to make the process type samba_net_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux samba_net policy is very flexible allowing users to setup their samba_net processes in as secure a method as possible.

The following file types are defined for samba_net:

**samba_net_exec_t**

- Set files with the samba_net_exec_t type, if you want to transition an executable to the samba_net_t domain.

**samba_net_tmp_t**

- Set files with the samba_net_tmp_t type, if you want to store samba net temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type samba_net_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**auth_cache_t**

/var/cache/coolkey(/.*)?

**initrc_tmp_t**

**krb5_keytab_t**

/etc/krb5.keytab

/etc/krb5kdc/kadm5.keytab

/var/kerberos/krb5kdc/kadm5.keytab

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

**samba_net_tmp_t**

**samba_secrets_t**

/etc/samba/smbpasswd

/etc/samba/passdb.tdb

/etc/samba/MACHINE.SID

/etc/samba/secrets.tdb

**samba_var_t**

/var/lib/samba(/.*)?

/var/cache/samba(/.*)?

/var/spool/samba(/.*)?

/var/nmbd/unexpected(/.*)?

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **samba_net** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[samba_unconfined_script_selinux](https://linux.die.net/man/8/samba_unconfined_script_selinux)** (8), **[sambagui_selinux](https://linux.die.net/man/8/sambagui_selinux)** (8)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUT0LGD0V736bFPVXD7mTedhy-yWsosV8OltbeCoXpSH3zkB325gYSxjXfDIzxSm92qpM-JZMZ6-gN5C8QpsWCysNesxxrbum_iMDi7lpV5s39rtOHBcBHKoUr0kDIyH9F8Ao9o7R6WfrpvwhX4Uqh_BeNRLU075YzllE8OypBXxc8e5jkBQ4Pe1FSMQdlWCvP651jPdxtOfAegTj32mGiaofFd1I_ahsL0I0asdtEAC8e4TEyDWkVc4jrH-Wc9bq_ULHrNjPqwUlqmf6gBLlpZ5MSAYNdwA3rL2sRW2l0h82sOI01CZyoFvpsgF0VTUCh8mDZCT_9UJy8fh31MD9vC7Fj4Y8GREP4ItYX0mqbgBqKsCo5_dBrMM95QS2J-SaFtkQ-_LXPXsK-p4_QGDFG-DjOgGpfhkGT_i9xYpFQxzl67PzBsaupb5kc8reeSw2OkyJy_HiPS01iKwt5zzaMjv1mqtmMKbyXDWlaCFXB0fLzTcyWcAMz5BJ3fPglpZlKHqXvGeT5oDic0r3Ib6Y-JzGUK9bzPHegxiH7qZOKtWmDUKNlZF9yZw7k1FnDbNy0C4xThXG8oACMs68mQhv1E3ystnGHWXjYGJ_SLZAts5u1JtDldwj79z6fclyIbwI-5uE9nGmGOaYwSLAyuAZaftnrgKq28wsJBs1CkF_NRh4z1Q4wiXVh1T_RVGPXSYL5HJFfRtW7UR0KgeNxkK_zk0vCAlc_8_d-Qn43ZW-35v74wISXSOIy9-AQ1-y_RupswUARH3f1c4cLT4p7ueZfs3oDTi0sU0Ja_CPA1aWGOJmKMSjFDjyhloALsPK4H9lEG_N2rKhyJYAeHfUhE8KevjCQz5Vvxu1EAyY-GE_x6EsCq569RlG3UqZHyKqXxKugs9oxAlGD9lbCUD310WmSXkdA3JDC2XRtLzSMB7JrBueitc_K5zGob6NEFbQkYLgrlsmox-V4FbUCIsLgecfCmUlhbbscuWXMtvPh-mb4l8OE-GM2LLV9ntrC3BIdbh-Ckk4HpCLfJ7xtYFS2GkZUEua140EwK9XCb7p3QOSliMQbBRq6k6agNJfP0mcZJXR8L41Lw4dJbKNLjsrK2GwWmap3Hc5LJtoStH27QZyfUR9osZqhAwEwUTSzzR9fA9xHQZGlmhsvaXFMLi2oVwfVatpNJBJCKbS8nRRElG0k8cXsnzINcMyHn8i_lUezT0sfyeAYAK73DAxq5Jl4V0CZjgN5xoaI4Nf-LsNZsNqM8BoGKqWMzhOYTAG0lVOH-WZ7yhQfYbp2VSQy04p6JneHBLLXC3o3i2RyR1fDBCnhzm7IzBKfMcxJj1AmXOalw8eP6nkZ3dTRFbp_j5HfMe3SKYfMnkqRFhLah3CxARBUBUrNuFOUy5-_QjpT2jC6S_Tn4FHRHbeoO4vyDuxoiwKazbj40lVdy1-Exy7tNpC-euj9vyfxGuFW3QzDyxw6-Ss2984SEsQ_8145NqsTqQSZvWxnLRSpNLbSJeW1xz5eQuBNe2cIRVQKU2XTQwNHuB-pCNtHrh0v8QBHc2UOMkgnfQbphUQRJUYkWr2VYIuW0djofqwKgh630OFoc6exX6hj8uHQsHGLY-fl0y8ByYogO_jQPqhnDSGj1E5MFyyV5WHeSLVkYE8hLhcPUYIXtpMkUhZOsxa9LOctO9fLnAMMd7f3hTTdi1rFzxiHqK-LHfIaCGcllWsjalfmgkO_7RV8rgoL8AFM8-BHq9LywAfqLkx7VxmOkJPq3zLhC5AhFxOa8bFfN6z-m0ya70HO_XkZrToq3NTkYAHmSlmK3w8iAtvVdSLtxiGWseb9Zs8dSwxtgQznip8Fa-8EDgdrSQ7e-jmcsKq4nosrsYB64BL_I7m2pPbaYmyzMy585Sr64j69B5qVRCxkfTr7nF5lTU7pUqilmjAFUPSl5JuEHTqfKi9hHM3PZH0_-yyh9XQgSKkR3CC603kAJ2yQwaqJPCMdryYzv3rYj1uoFb5SerA2Mb2V5bDlqYmUTAqw6oFwSDIpeZgjD5P2qQNaeJJsJ5vel7-hJ5DJ1EMrTc4rJlkUQRxVUZgHdT5GLduQ76dtyc3Q0ZJiK7Jsx9czea7_blkrlRQ4SWeZMdCGFvAieVpMEs5Bj9Mimb92VFrX2az4L7URDXSxKz95tkdNL2D5oiDYPSSrhGMTOb-_L6BmbuiDFeygbpyP_hKwWT80DqWpI5uOnZMeUU2S1mK2XrvpiauzmQMVOI0zXxxbnvXnhwiK8V2NKS1assYTaIGWgwDBO-KXsLaA-d833VG1iL1VZBmxR3KpPQPEmooXGSl0vPNmtLVe0rGokI7pmCKN5dVEuAEVx3wtVFT74J3wMI45UmYerXz841sgXGTCgmMZCXn5943gl30UjtNwb-LoNmVJxrnVEOIoOkWrn7tRzLJ97S4bJ7-QMUEUgDJXMGMjbH51apzC5BeMigrrS8GeEy-xnPE4Xc9vh3KP2syzivZFLWUWzKL9oo5Xjy5FENw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRm6lyFmuPTl3oFBgGnMIgZbFkz7TuQ6fwuthm7nUDpMp46FDvC_KLy6CZrUvaxsjXof28gRygybh7fqeUKaKp9amc3AQ)