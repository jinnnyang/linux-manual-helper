---
title: netlabel_mgmt_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/netlabel_mgmt_selinux"
---

# netlabel_mgmt_selinux(8) - Linux man page

## Name

netlabel_mgmt_selinux - Security Enhanced Linux Policy for the netlabel_mgmt processes

## Description

Security-Enhanced Linux secures the netlabel_mgmt processes via flexible mandatory access control.

The netlabel_mgmt processes execute with the netlabel_mgmt_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep netlabel_mgmt_t**

## Entrypoints

The netlabel_mgmt_t SELinux type can be entered via the "netlabel_mgmt_exec_t" file type. The default entrypoint paths for the netlabel_mgmt_t domain are the following:"

/sbin/netlabelctl

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux netlabel_mgmt policy is very flexible allowing users to setup their netlabel_mgmt processes in as secure a method as possible.

The following process types are defined for netlabel_mgmt:

**netlabel_mgmt_t**

Note: **semanage permissive -a netlabel_mgmt_t**

can be used to make the process type netlabel_mgmt_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux netlabel_mgmt policy is very flexible allowing users to setup their netlabel_mgmt processes in as secure a method as possible.

The following file types are defined for netlabel_mgmt:

**netlabel_mgmt_exec_t**

- Set files with the netlabel_mgmt_exec_t type, if you want to transition an executable to the netlabel_mgmt_t domain.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type netlabel_mgmt_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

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

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **netlabel_mgmt** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX4KwOmpKu3opg8p-GdwI1Fn27QArBGNV4rlOkjBBgZwBoFx2o1Den-FvJy3myA40_WjfubWcKbDqRUuvejgGzqBzIBx93egXuFba5u3tDA3ZNK7Sb240qjiFq-_1_Ei1_YjYG4vCklejyfGw1imQ7fok1rL0_rhj9VAcm_UVch5DAe-xR5gbycDk-CKf5MgrkiqWcURNS3wfAyDen3t_PqfIWKmk1dH9pehUJtaqxkbzQ30Mkgtl74feZcGjdSXNg_AGGkT_05tQAMoK4i3O0u5nEyC4O_1J59jvQ9guSgK9NsqgIXUfd34U8z3BIwN39YA-fkghfFdpnnH4t8TWnxj4Dc98x9lVNHpyqb_3K_qjLFIMmtB25mTbD3b4UEkVH93oMY0bOGriM1Qqe9duaKn6wAar9TANi7RCm3WUMw5AZnxm823jJZOvZWXtwmtSRT1fnWgXZ0kCM_S3kqHrpg820sYI5ylsTeUbDEYr-S21-HfHg9Uy_AfhvkDiZ9fH6h0QbLbzYbl0RASwzyjHblhnhC612aFz5Nj-OgkSKciCSm3h9YWkYgv-QySFwY4mDIfXZdvSsZOx0AlTuNGsnC62fUY78kNOeZUQhuN_Xd8mTR2Urza7FEh1K3no_ltjNGdnQHZiJHgn-oguo4NKemY_odT_zv57C96XOcRk85COSym9jht586241F6i0hh_ISTXuCHaDirhVMBUDRsCVtFZtukq_TBQIgZHr_BvTlmmV-eYJahj77u3vE_8adrcMRUVnMYSPV9E0xcgFapK4QZkcVZGUj1ImbqSYV6avGDiWlMPnqIZ6dM4uM5t3y3YMvVT1rIH4H0ymwC1dvzrrLpY5cm4-45RRxXi24Hei7HKUCUtjHcsnLoUqu0TK43z6v7_AiNRw52FQKtQzJVX62v08MYjH-Zbkdk8U2_TH_My2wWbqSb-QhqzTQH1Rc2E7X3pFLo4dSyjfCU7aleWXHa-I03gRSkpkJXWIlBI97M0SrkIt0YtKoQupSxOSRUhvk84JovaTGDu9m_xWDPjM4_SUvmSGX0Xqxoz5qk9mESKcaampQ-ho2uckZijoeluDPz6SFVex63Jums7zWSw8SDrBkPCJ85RR-IjIwpZMwklxGGHzo-f8WH7JKPx7FWNz6OrU5Ck8jIn_T8TnRRj5eS3U02H0Q-I5ywPufoPqHl0ZdjkdUMsZQF0QUjuv21DNut9TMihqdlGx3TckILn2Ho-Dre9XHYrVTcZ8H7JQPOTGgDkf-vPNOGwu-Ia9zd9vAqsAlY4HTZcHaiwCeSB50lR4MJRbpjjLtr13quL3MNkaq8uSNYBzSND11cdfqfX-RRd89R9UPdexE8WfLqGPs9croGI2z2eZiLATu20QnJwOsovw4CTakQYvzALnVSqan6jSxluX2dygi_x33BF4ySjZ9B5XghMF2ZGx4XdTaTHNN3aUNqL81v0hRpHgJRjcYjddzoZopvn6qk1n4bFeezfUY63X0Wult3lZTA5Q3WqOx8DNOk8_eaDV8t52dUqSf8s4-klk91gdTV_s6WAnK8T_lVGmEgFA3oqlq2iWpiVZCBJnjkwPQO1UPB_OmqVRi920aULFujV7V3O3CVLq45vYC1FeKycsbyHI43Unm-4w4JhaUru0-T1mgOJJVhsTKGJ1PCg1b_3GfMc7f6IH5dscIob4WKb_s1ph3Cu0l8II4iNp22EKAa0Cq8ZW9TvrZatuNRJMxeTu-yrtaC5ylW6_nvkCP9M_6NvPWryEv0MP6FXQmCcb_VqnjMJ5pGnMJkOXlU7HrOL4S68Vt1pAGPo3yBwJTS-x76C8UFfxLNKh2dPIcWkUmKLgRUh-ps1QnRFNr6vD6drdq9hLcZC81K_GlxMk6EVFbk26EbjhMhg-QYFMh9ahaMl09LvrzutnAy7tujnSiJcw95wYh7U3dag6XzgzxSXFtRhFP2t_OjrOc3Gp82wfLcwvWJZB3eFuwx3bp4GfMxA9XFAkjCEW2Nq6iA4DU2EYA9fK6wWcLypTWG5Ozt4n3MANpyLg4kAF6Iz21FLlH2-_adAeQ91xy10svb0sRl_HrBkXLRqMymZJ2sTFQ2LjAnX23UOgdttc9KYXjDB6wt6lmes2imFZoZ2fp6x38OqZRwFbOGgmBR95UcajMepkS7tE5N2Vjc8-GJhrOLmsJHp64z5E4SdlqZ-hYrJCJOrVmcPeLVosV9bz1W_ZEo8v7RvDfE6OAL4u-Fjz1Yzde-OnCGn6NebcPFd9-htvxVEJNVeY8OWy2PtMzgjvL6A2dI_BX0t1VQy9MciO4GCW6vt8-a9LlIpC_HbmDlRJqyv9RAwb4kX2AAFlLT6RmKwdMDLZKoOaggNm3OHK7S9ADO80vGrDAiT4VSy04LBe8-qwnoSXNAMUkzKI4aHkGZ0AM6qEVXG8zYfAtmHkcz5oWJp9ENPDb9VVUPwmzlRJAAJkCpJbossQ5_pJ5t0pe2lng1chz4PddQ6SP6CSTPe1EQyQumqAPh7873LKlUSOUtis2YBAbjrYr2Q&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRabCU1gMswcJCFuHp-Vq1WfNA4iBS1XBLdCj5PC9mm8pV3Rqez7q1FngZVav9qpFKOF8DzqrwOdH5Vv6KZ23a2-V6z-g)