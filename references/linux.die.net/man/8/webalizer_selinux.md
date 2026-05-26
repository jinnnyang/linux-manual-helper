---
title: webalizer_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/webalizer_selinux"
---

# webalizer_selinux(8) - Linux man page

## Name

webalizer_selinux - Security Enhanced Linux Policy for the webalizer processes

## Description

Security-Enhanced Linux secures the webalizer processes via flexible mandatory access control.

The webalizer processes execute with the webalizer_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep webalizer_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-C221DwkQpgp-4tILu_n3nm-sz9idRIivJOeesebu5obz4iPkA4mrgROPGzvPkt-d0i2v-wsvfF75ndfJKsTbrV0Dl9U7GN9HED3XAOduleWRjWp40)[![Advertisement](https://s0.2mdn.net/simgad/6492130996153379159)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsv_jiRChGlWzfmytewk_8KbQOR-aYJb5WRVvuZ-Xyav9fHC8q8PdUg61cRqS0oFy_LP74Xapnb2bEaZ4ZkxsLt-kvZ4OFMajHj0DKwqqKnDRILrP4Djo9Tu4r-GqyWbU-EqY-6kOSMaVIumwR4uWK5RT11ekNsGSqYgqocB5-pYGcr6cFo8Ug91wrMnfd2hX0op0RtzhAZbwgDA4KbIwvgMQTYoHWkSyqX3ir6e6CWrX2LnoDhYAiWkQDulHkSDem9Xas_18GMclW3KT_dgKs2IsO88KIYYHl0bpNx12_mje2hCOOVsPKZVj3gldnldmb0Qe9zf1YjPAVQ5pHoUP2DQtpe9t9snEHVdzpnt3MQjZDSS_5AP75u06ByKHx86LR4ZmASL31u2hg8urNR68Dyvei8uagsryF0Mjvw63dFHA5o9EYisS8q-fcFPOwMQpf1VF1PF5jcRKv4eHlBVq1D5exzjarTOoIgfNf9hw5vqYkeu9eDa_iKjBnXmINyQnE9znPzgoudRcwikekVm04oq_q8aQY85lTTDvt5fSU6d8SIv-Weo6_nEeBzXxLOL-6lYKEZd1B5oOtsihdn3IO6lhoL8qBwV87Bohl0I2HMEzruv148h67L1_oVPp7iYn6rKklCgTcrOh9Y4V313GOMd3rdC60F4ZD7FSz95UnLtleFLiyo57rjVj5ymnCAodWQfqJ48J4Mk3CdHWAL-TysElEsm33IJJ7Smk81_cUtcIuhGOETVr7QLt2GKwRMiBq0hr4e9LCgnuW6W2wgTnlUg56KLAGP9-0KXPLPThuFFmnZ29qaCA_Yw5-_FFFzmQ5u5YCFBFgLbojKm7rpda1NU_CEGBprVLyYVQJTVieMKk7-CLbJcc2iRF6eJt2NPngqEYwHU29plhzUCRjC3RIiRnZ7cFD9hrEAm2PBXprsPCD1GcTElhLcboVml8-w5sBSkdKL3_Fl6kZnHF_NKj_9BicFuCQnoCBe7NVgkpN-TcicfIJZsMjW-pq_hsSTsxpeZOOQBdJY-H7xm5-fz_PYv7ODSC2ziOmeRVyLj7Lsq55klm12IlmIOP_UOCqzx6hFOtKW68aXBzKXzXxzMU-274O4f4PyppA2Vc6HxWrVl11CmLXko1IdhgWBCzehQ-5O8BPLt1CnHzVdi1s5xWAgHXFBSIP60paP-5jTQ43Uy_t-_ZlppYpIspYorxxKJ6Abuo94BL9Pue8UraLMN2LNIeDboVacp2QwLAnkMSnkovKDApZn-kSFiYn2HixouuU8TTVbg6RMga2Ve0rotItXZEOrbr5SYsmat94TQ5WxP5_VrNBB7NhXiYLZn6smFIGtIEI2mOw5YB1XVz5TGt0hz1Et7AepJT7gUhblH967l3EdKZ5jlSG3ccydgZC52ULRgofsUcexVo-uZR-rH2DGygEAeqaess_gHbNIUmcVE26fsRqKA50vtuR8zAdfB6qlH3n2aoUhvuM49ix_XflH1skGusLBfq6X2xY_0jIc-uHa8CCu8CoLNrPuvY5Oqw_ic-pNWDTHOQ89wF6_P9pd6cRYTp_b6-H6z_kHLY8HhEVhLryg1u-pdS5YOeSfMgnFNHb9iHK_mZJHmR0B5Z2vMf7U7LQ8-_w9N8U89zyqmOkd2vV61FtKD41siKXGk5tF4P7ZKA0eKr7F58VgJb2_GWvJhPXSWs0JsvyTXNgZe4ggp3601JejwHMqcpSA-fltG3hVJl62tBbvtctIeLddOmI9POlKd7fTOwhEbcNTodcnkNU3BO54aU3zzevjv5PExvZAgC9sHsnNHPG3_K_yltlK5VZvUWE74HZp4FGNBDzGWd9otwxB0dIxFlcLLSG3NzwPn7SG6hFo2gZV5Ut4iYijjpND7Z8tgjey2A2RdOB72OLzBbZNQgNm1GmbUYgR6&sai=AMfl-YQrtHKOjeDadaMMZJToafuw60Ftgw5vS7xCEDB-IBO221ISR5bDY5-uTdqToG5XyIHbuugg-bifN9GeEEmHQXyH6Kip68D1-mPvnF0iWLJ1e4icJmhnoWpxQyXimFLEU-FCrLgk9P_yJyzJwrbu-XLo7w0-VI8i2TWBg8ZTpy77IALAhB0TV0RnhBauUCBMhIJJrVVYDUDD25VHmg98yW6SUmS2qI6qOEYnXI3jEtWwewaxrI34iMtbIIpyzwidnrd5VNsKh25Z7HLB1zhjdPeBZ8JzahEh1dZUhnU-LGcselmIfGD1nfV4y34MFZxrYoWqdNXsF0jmKMMTzfv6Ofy2qx6prsuJ2uOh5OlRCzTMwY0TFRlNP3Z6w5GwNvvqua6lENy23TH3kMAkKQd61gSQiTdfDtZjA3OPL9lGcdh0ndA6cVwuDHQBNttrlI13tTB3hPZpHncqnwVQDgVeniyWRWM5RxZlGjQdFHdPjZOGV7zCb8aLMce38Cvmqzdt3BqJ6jic6fm2P_eJbiIaVPYIzhA9K1IQV4eXGwcZmhPXgYv92sOFVrcyOnzSovMhhSfwzlF53vSd5Yg0KxMCkV3PR1l_AdLFjexdU0gkvCWavu-qBC31qtUpCwfeAuF-0MqMp4fYw5SfSeFz8QVfrHRnMx6LjVPnxAmkFS_-tK7xQAQNfCpxNE8jdrhfgsQAOSPLk3aZn4aRP1XyxSihf47rUBmdP5Wwv7fnZ8OA4X41rmcIl6wuFtMKSZpBHkAD410ZaiLu-XkVsE4ANdGM19UGfY-2u0py0E3i8odZPSiFr_uuPypqyQ0uO3Y07jjlfbJZAZfn88Zzojw6lfq2DRqtq1K8qfdqmW4Ez6Vv58LVjvr1&sig=Cg0ArKJSzJr0Nllmj5GX&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaWdtYWFsZHJpY2guY24&urlfix=1&adurl=https://www.sigmaaldrich.cn/CN/zh/products/cell-culture-and-analysis/cell-culture-supplements-and-reagents/fbs%3Futm_source%3Ddbm%26utm_medium%3Dcpm%26utm_campaign%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_ecommerce_TID000006218%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D22727399497)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUNgoAMdWJduPzZ64QrTPcwprKK1g9ePdf1lOc6pYEzgnU_A4OS3w5EwfgNpMRJUxeoWa09O9uPc9W0gVc8W1Q-MItEf5rTrBKa8_VKb_vHVLz5Qi_2GL1qHZL3GxPN47X_l1Pq1Q2bIA9GCI-cwiui_z3Ohi7rqPnNdAEGBaeyxsZye9_U3jaHN_TlGaRQV2ei2n-5hRYmR__kVAisZ8EHDv2MsVWzC6lrFfc2tBZxmU2iNZZhpAd5Ycuk8QLYl-OXLtANcxep20UuiQ-bJt86zmbup_t_uTa2J0k9QRc34qO_zrFmayqABpUK-EbFuZgdthnfYnn0Me5x_dmMNdQ_3da-Spun5DyCSQrTNNxED05L392ApmAL1iNWdA3A3eiX0Z18rBjXCmcsgdp-d442mhfnkHYvp94dKRH3yO0o3mzw8viKSkl8F7aDGZjq1cZrcNn9wLFT5L1K2qYWZd9MsG5KmEpAP1bbdqDkZGdsf9THygg6bKdZOoV6TFrV-dZaLC8_mUtkuNG2mel4KDDwiAlIqM1CjIjnDc8wT7JSTZ5aTFwaLilk9L-5dwuPzSA_H75asHhremY3nfFcZBHbLJv2c8Sg3XuPotdXjya8HZeBgjK7KsLl8LGAi7b3GlJFing9m1hQOtBfqIXeb_m8R96faCUXy14M4jxMYjZ5s6jbGd8zhSGzXWrEZ2PMNVNE726iZA5mEUI0yVylDcsnbhLV7MW72uV0z9rVSzo6Zc2EB5kFcyTgUR8cAcjPN3IwulpjSXHodaer-Yo79RAyPlL8FMs73_ZAjVF3DHMOOGQ_iRBPSPIzghtkRLKMCH9hRfTeJsulfmsmgXZ0PZ6zHuylD4hp_liohKdVhR6IxzY5WiK9DIU1sV-pA2M4wKs_0gNYftVllubKttEQ6XZthiK7BkaplAeM_aE1XjJeOGoAyLFRsEOLM1Fum-ruiDWgtB47WPlWR9Cril3KC9KOzsbXGj2dmSv4SpCaENI4xmBTpqOQS3mcocO5oOCgqGPNid81y9WGrt4zlffHW9VXvKPxZDFYsWOIVvybw_kaLA-A3LWhEXD5X30j6P202l_xKGlMik1cEroU5w2pgusg3vG4vA_KXYY8eLjCrfpovnW6k6xUHl-LcpMdi3sPrrhVhFdji1dbZ69cSWQbajw7VmvdAw_-aTlPCrNYnTXxMGV1wegPLFgHaikjcwmc53TSlCReMCoB8_Dyd0yeL8uJouXGVV9U3CyrQbltGVRORq3o0WVf9FjiKPAR1uQ9QKUZrt8lYJh6IYysOScnw4-OZyAAvTxe3qBbwWoDEGwXzJsGdkQSt8DFySXyaZ6mtVaOssWm5C3gex4sdpkNz6zSQj3-dUxk1K3Xh20s9C5Q7DH8b9Yqm7FpgSRUoZc8oIum43m5e0bVhWv9phMJOY9xrBONMvgg-ZBAIA_fw2BqHx6AQhGGHJod7mqz1CTxqHGOkyInUjTnODVWiLAngCx6hDNogX59zaEMUSDAYK3lY0XB9xma61PP1OqXT-WYQ_Pe29H_v9XBdCXTYDCof-tIs3-fudpBOgxHGuE48iruyilB2S7oKEhOpA2wg1fDnowbvJckrJlwVSDuHjh44u0VLeyjrk1OXi5ASfLFN0TITRGDFShxbqzeTorAmDV4473sBWoq81lKqT1E8dT5KC4uqzItlGw4Chdf9M8j_yOOY37I5aO_1x8m7IBrMJrhhRqVwW4dc9bClwjAkhGHvP58XrzaBxStYsnX91GJf_LLJSsGFwUP-Vts_llVgFv8hyaAu0ZuOyyXBypLFtjeWYP3YkCUg03ngK20j4b6MRHQBNQFvspixwXziw0Cme3PIhtnG_cGJjFIDCjZXc8NX82zGB72zE0h3NLBkJ7AghS3b4hOJ4Ao4ePVj977oL064ikXfuXtVOUy5QblA2WNfBA8LL5mskIwBa8JqRoY4arK1p6UUEbFkEKVGdW_SpNxMg77PIx9yRYawB2nPYjCmNimDxyQpyHTAWbJJGsD9wevehU1qTHh2hwXVz0H0TyTcgqbEqvOvIz_Lyqv2LuFNtgEI15csmc1EtbfWVEXsXGvb09-j8EDSJJfcLrHMnf4XJWJgexqjPkNOORrS_OywpE66tmW9gRPyzUjC7BWhVsKyaGZRx6xCNKwxZgi3riuy3xdZZT_Zx8lJ4qoqiTBo11b-zlQTi3f5VIhhts2gkSlkcV-mG1XbpAuTBLXuDpPFgLqVQ46MkMamaxWDL1oZUWiZ0X15tQO-4Wx3q9jPfad5r-2XRh0FnL75J0iR6T8fKhNJlh30VyChj0wJ1pL7Z8r05Oslyjk57dq3zxoBTGitK-WnE5U)

The webalizer_t SELinux type can be entered via the "webalizer_exec_t" file type. The default entrypoint paths for the webalizer_t domain are the following:"

/usr/bin/webalizer

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux webalizer policy is very flexible allowing users to setup their webalizer processes in as secure a method as possible.

The following process types are defined for webalizer:

**webalizer_t**

Note: **semanage permissive -a webalizer_t**

can be used to make the process type webalizer_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux webalizer policy is very flexible allowing users to setup their webalizer processes in as secure a method as possible.

The following file types are defined for webalizer:

**webalizer_etc_t**

- Set files with the webalizer_etc_t type, if you want to store webalizer files in the /etc directories.

**webalizer_exec_t**

- Set files with the webalizer_exec_t type, if you want to transition an executable to the webalizer_t domain.

**webalizer_tmp_t**

- Set files with the webalizer_tmp_t type, if you want to store webalizer temporary files in the /tmp directories.

**webalizer_usage_t**

- Set files with the webalizer_usage_t type, if you want to treat the files as webalizer usage data.

**webalizer_var_lib_t**

- Set files with the webalizer_var_lib_t type, if you want to store the webalizer files under the /var/lib directory.

**webalizer_write_t**

- Set files with the webalizer_write_t type, if you want to treat the files as webalizer read/write content.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type webalizer_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**anon_inodefs_t**

**httpd_sys_content_t**

/srv/([^/]*/)?www(/.*)?

/var/www(/.*)?

/etc/htdig(/.*)?

/srv/gallery2(/.*)?

/var/lib/trac(/.*)?

/var/lib/htdig(/.*)?

/var/www/icons(/.*)?

/usr/share/htdig(/.*)?

/usr/share/drupal.*

/var/www/svn/conf(/.*)?

/usr/share/icecast(/.*)?

/usr/share/mythweb(/.*)?

/var/lib/cacti/rra(/.*)?

/usr/share/ntop/html(/.*)?

/var/lib/graphite-web(/.*)

/usr/share/mythtv/data(/.*)?

/usr/share/openca/htdocs(/.*)?

/usr/share/selinux-policy[^/]*/html(/.*)?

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

**squid_log_t**

/var/log/squid(/.*)?

/var/log/squidGuard(/.*)?

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**webalizer_tmp_t**

**webalizer_var_lib_t**

/var/lib/webalizer(/.*)?

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **webalizer** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)