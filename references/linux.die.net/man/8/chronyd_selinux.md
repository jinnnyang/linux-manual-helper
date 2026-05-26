---
title: chronyd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/chronyd_selinux"
---

# chronyd_selinux(8) - Linux man page

## Name

chronyd_selinux - Security Enhanced Linux Policy for the chronyd processes

## Description

Security-Enhanced Linux secures the chronyd processes via flexible mandatory access control.

The chronyd processes execute with the chronyd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep chronyd_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-COcQ3Jx0pSaOSZIZ3OQ6gpvivFf2siK8RdKuX9EaJzZJAD0fjWrZU7ACFE-TJOrRGagJGYSEgMjefI1LrINkAkWDRpely2Db4ts63g5DcVZQ05x8g)[![Advertisement](https://s0.2mdn.net/simgad/6492130996153379159)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsuR2Z9SID0Y9GmaAz6jGzumkDDyOGOOg7UQqNj5rHEhcGhfL_m9nTfS8PuN-KWwD15dElzAbCSKyMHe6l2SawOtwitvYaGG9tQnFTXBdjUp2kS0eW7GK5kfi7A5y1DnH5iTBFYSoct-yhhJ0pUpA09DbUsLaLtmclPC3vOJKwFGnWAb7nRwWqlDXc5x4uqzHDJ7fhOSGqAQuc5IfpLV-F4AhO6PlsbTPPPM0j5Fj__nggZiXOxVoEwTOkCIhIN1Sgi-IqEyzdfW05J2UassgZPjG2F9NicLoA6ICBB2IETsr9Gphm1fmVIFZvwAirS4EZt4lexiMmhuFBTPRkFNzLVnFvKFA8FmePBTZ-v5fnNUq7dStmcWB1FYghfQnUK9EuaMpAKjMeZhlvmmI9Eu1COdaMTdBi-ipgbFZ13hC6XtX2v8jVW4SdIEdUTrDAcZrN6eFxouKI6FnaW3FGmMG_CkiOJdbPe5VcejBOyf5GYnk2l3A4gDOweYLiTVO_iPTQcNpmSe9lT-E8JFM2bXOGBrOBWwdXyydSdilafXG41RDBKZ6EVYeg5O0qZaVZB78BdfiMogYmZc5MVQUQ5ZvcnYbX1t1f7184u53nV-GvGGGAlSnPlb64x4SBRFcn56ow4dQrK1xCjIwdTj9Wkr2YWhLPg7r6syYDShRJOInaXH4UglGRSJ3SFlvV2bTAMZpn0Z1EYqf4JsS8s2diAwZ3ga3PBhloq93tbutbBmm_7VhNTiVAvQEPKwnvhF6WUBo5wsnRUxbSOmdMxh_YkZAeEEJN9lSFiO3Tc3q-CvFmmW6sK86-WuaMkbYyJ1IHBjd5yj5i4_jcJHdhmvOj4xx-LrRy58o4pypCeyBPpgkwMhsaOuPwndDyLsbvmBK6gAuIViapYVUCgxUaIt2x_LwHCqTn5KQTYd7oILI9DbtST2mZlXyQwRVFG2dIolFVJp2nFswiGp7NDFVKVyIjZrAHhUECAPDSv-xOyFJnHlRsb6CCJ-Vx_cX7hSTr08y-dkXLNPyhXKHxd46veYCmK0mVXGZuh3fRMyRLcPgKzgCzAkoecwvd_HJCmue26s1ayIG0zKsBvYSXmt8aqGkHMH5_wSl39WbQJhtLGhfamt5-9A2zbrQ6yeXYhPuprzAIjKQEpiqhCQdG8rS7mxfyFWWwlliFlVx_CrpS8MBIDa0k51TrIScJcL8EvnRswnCV1r9N6T4phES12Rf0Ee4eQFE6f20v4uaLDNKtlQew0qvKKtgLLU_EottbdmkGD6fKKtjnepzTPypLwb7gIccZoaNK9NFcudMQQVI5tpwc4oqECvLKDBmJTMOPxMKtAl-I4UBBHfYM6HyzM9AwKnxxoH4SxKcVSJy1SlviuR8J2R0HX_DVVEYIr9UEcrvJBSXRfgTKqcmBRV0t5hzKnhtiGQBTIPZ8_ul34rgWtNaiftakveqEOl9CKlhkuu8_aT90BF02CjB3rTLjYxmCckjAhpC7t2IdiHx5UjFj-Am7D49utE_0uI8y3yAR4phej8w7ctqnwMOkl6T0CP3Lqx1zFwgQQT9JgU6RwlAdvAvJIoBDh5GikVZD5TSsCnEXsfqXyEXtf6DdsWdXiZa8VefvaD3Ah7yoqnUv9QlVzX_G5kDwCu4vIv7tyWK4WXw-F_sSx9n_0boeEjCxUMmMzLn5LCav4YjD_Yjl591gLh2ImjFbe2AJQTn911BjP3fwZhpmBpnhVBWXJm4I00IkZHcJ8Y51IxhfRfXLfwYnA8Qfie43kXAC42JqpFOxCmwXUIm9-rsEBt5fEFNJFIljn--SGFi_t47BZlRKw5Tn2DLhSfROV4tRGcw3GdwTsfdVIKnDhe_AalZ__TUumSPg8hRWtYPY4yHDWE8NPWg39raC2eNF6BgoTSB_y3Ez-aDQF-4idZs442q-L4WbV1&sai=AMfl-YQF7dTVbAr9bOPuPeYGgG2QPe5-9VC030AGA7ei0NuKjso6bhnNm7da7BgJMK_lmCEcbaX72vmin-t5_FG1MFMmR4cAxLOTWk185B1tGG27Yf0QMQOyt5BxEQqXgMYYH7LKBSswKn7pgCDB--g-xNKYu8w20FhP0h-KZhZqTIZOkU9M85X4nvkTmlryWyI-TyvHoVVDtLkVhWoKM_q3PnhvOtug22sR1N68pmxh634fWzbpQeQJAeR4aUzT9hJq6rc1yGPMqosxD9MSPpuPx_BxM4i-nRcyJ8vHG54uImTxsIesWNzgaXR0b8atROo6PuY95zcVCoCGyOawpU4ma4LlkbjO49wZQ5uV_qXok13fC5d8ttaHmSJyomRfRCGIti7FVobxzJ935oj4R5SjLeqxr1N9Y9PXHWkcnXbVNE2K4patFFUzb9egDhcOe-zwg2mA4uz2ww4xzdqXQBih5ehHKKyRk09CW7p1g9vUe4w5yt8IJ0OPXlRodU62-t3OP6cDgVigEm6udawol30up5OQXvOU43gZCUjhHC8AbsNmdzZlyNWobACmnDr1RVd-I7UG4cZ50EWq29QG7zqQ82Ut7JUFT7QypXh5UMVqQ0DelVOEYC_oio6fzf-JW2C-xhcM5LngMV4MzkSTdRTd34kAsS73FpRS4WOXFjAmkeFOpnFlHvfJjEL9MdJvfOL7ACMcHRae51L0rCdfAK_gZp_Pe-4n-5CxYSCV1X5M2JOoBhrXrkcyMtwaJILuX6oDzvx7H4ay9QqdB9GRZwEDfRftWxah4JDrUS-pf13Tuzqdym3LKa94al4JrBno0Wdi1qH_GZykCIx1Ks_gU5wblvIwIMbqVpqsdXE_ykJOvxXcC9rj&sig=Cg0ArKJSzJ9KOYsPYl_m&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaWdtYWFsZHJpY2guY24&urlfix=1&adurl=https://www.sigmaaldrich.cn/CN/zh/products/cell-culture-and-analysis/cell-culture-supplements-and-reagents/fbs%3Futm_source%3Ddbm%26utm_medium%3Dcpm%26utm_campaign%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_ecommerce_TID000006218%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D22727399497)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXBxteJEqx6MEGLhu_UUif1riB_5Um_UyYZL-GZTb4UA6A-7RiWJrbT7cosdmTfBSzZ7g7pzkYp0rZQ-LqlEaTNt73PloNv3AvpWrHD95UlY1ovEtqNSzevZ3nuvBlDQitssNYn9ukR61lEfcK1pb_SYUWtI7P9NzJph851goinMZDVnQuc6792cvIg69OBmYu6jHVSqvo1I8qHtYiPle_jn9Arzjd3aXSAPPz4Fr-uS9NLF274Bu0dy_95oxa6FuFlAnLogwqoh2DiUc_7MJHErBB4ZHQNo0tc4SLyFdielI5KrM1HPW22a53_DiEPemasGDEzEFdZ11abxESWDZGCRcbWYZZjIzl4xFsBCPi6ioep9b1rTcNDkcq7CrkPaEUiBub9EgB5gb0_CDtfEvFW_7RzULMOok3P6TF1jGtWKUFU3UDUvayGPO6MYbDsDk2j8VYFcEG-dUUv0ss1dkk5I-KhW_9wvpGZOVrfAALzVgKKRQ7fTTwmNILy3i8rGGlqjqHuJAthNhI1-egZv2TmMzdnPGmu3kqA0WUNd8aMYPIKXZkwKPuLyLIZgS99ovqCMb_mcgbIxK0s6x7E_8hSHBCATdqDrOU3cTDfJyL0GVP9GmXshhUvgsnphCaFv52Icz4fRADbKXleGpJcPJprlN7jfrzwP9y0QGOhaHxwpTncgu2xyjirjog4UluXQw_fQvG_XBoPtsy4PWqGibscixAuIWU1uTCglY8hUtzhxPG359SrmHCt7dnVdLQ4u6yvaHwvYen7bBMqFzTqXIsbNJplce_FRkrxldHqKc0fTutkwdLLsJo_MEiA_kfBdKShi_2UEr42ksQ2nQee_kpqMSiP9MhDYloy2-BZk4ubJ71bkgeOqxLPTZZ40KiApAdogv5jEtcb2wRF2DQwlQ9cr-DzdpVuNEkK7UVSG5ZsnHkCetqzLc-FPDEOueHXWfYxuZ2Pmn5I5B4BvjbHTOOEiSAgJHTo5jcHBMkfEGFSyS0w2PToMO6_9dr8Q-L4bjlUxO9KU_jVMBI-_88UycniBYx5wVWGUK1ZAZYDPmASPTtye-0g1tFqkviWsu-XANMRvApJ8jwCUnd0JhFwDHrAbsErLhtkJfF6xzH3Pv4146alF0a9fDznwgW4GP5sjMPwR59AUqz4c01wo3q1yYc5i67OJNFAkt_LUIQpL9JsjZ90TParpAtKOPmEcry7QTUdMtdQehvOh9FP-9bcYX6_IvRLra-6I9cxcFHA3xQFYATeIWLA1mXbIaNwwHXDZyesr1W2YG3Z_kVvrxd5QF4cvUBNfcGwfoJ39RsdYFSiGVtWYO7wxub_0GM4gXzhPFqMAfKAvwvj1JDbcdWSBMbk1Ip1y_2cm3PHXby2xtC9-QQEq7OtoeCUfuDA_ESfw2mB6n8qB027iyLypEm3XZVaVpzNEhjmfjiYGhq53X9X_7GUDSqZzfT_p-K20n-8f6ly74o2HQhMqOrYmp3mMjv7RCw9jeByWTDJLr_gFCscgiC4L7dMyYdeARjxvazRH_Y9Ywf_xS_Q7L0i2NxIH18BKXjjmdmwV6FXw2vhooAw0J2jEvWbk84yx8pBfJ2gDl6jV4EYt2GFfN_bIoajBM7ST0ViRdJVtPuhMesD6iea3UYyP2rugEfljiXDxcnd3wWgFyZCaA0KiG49qRk7wE58I_-kL1MhCSNKY9n1Txv-CEhQvw1_jP5_zfcpyEx58jQ7i2ZEHeX_BUhi8NyzKpCk4xTNY7lBct37hTmn1dBFeFSkNMyBW4uwWipJmMp3k8H-YmPXvH_R0pkT8i7wQ-O8Db_6q1lRyGmA5efgPvzpAlTgTKc-pzc3B1AsuY8z9IXRl1recZip7JwKbKhh5SYvIZzcP-W0Ku1p7Wsinw1Qaaq09TtmaEyTnjhqDf0ap2663HtKqBjP3JcGIs6VxX2PxEfHPN8CevV_HzQBd8SVRPxJAeyXXRKdE-2Vu0NNgCPyNteHRyF7SaYqmB02lsCMmQkPZxkt9sG8o_CTzaZDJwwJc-DlRDozxi_4qaV5kX59mS9ZTvXBSFl7oujmjmY6rgH_G1oIHmIK5SJtk1HkSou9j_TmMjOeGJKV8O7VYWuwgCUAE1xK_EJW8Ka_BVQVq8rOgPMlLP3l3fYysNzk01QzE17ohlMPiVfxvY_VRXpkjk4VU-mfCZDHPuwQQmjKSTQFxowKhoi2N8k5WkSXyaoPb_g_yRNtC35A_Ylvn9HUn9APxijam_ebSfptUPi_n2H2Y02su1scT2KXPO9gtJHmKF8vqUAN1YuUH4alflEfKF-JDl56P0Rc-wYoHfOMF1WOREU0-AUY86Bh950n0mKQ8y09h5Dc9jUf)

The chronyd_t SELinux type can be entered via the "chronyd_exec_t" file type. The default entrypoint paths for the chronyd_t domain are the following:"

/usr/sbin/chronyd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux chronyd policy is very flexible allowing users to setup their chronyd processes in as secure a method as possible.

The following process types are defined for chronyd:

**chronyd_t**

Note: **semanage permissive -a chronyd_t**

can be used to make the process type chronyd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux chronyd policy is very flexible allowing users to setup their chronyd processes in as secure a method as possible.

The following file types are defined for chronyd:

**chronyd_exec_t**

- Set files with the chronyd_exec_t type, if you want to transition an executable to the chronyd_t domain.

**chronyd_initrc_exec_t**

- Set files with the chronyd_initrc_exec_t type, if you want to transition an executable to the chronyd_initrc_t domain.

**chronyd_keys_t**

- Set files with the chronyd_keys_t type, if you want to treat the files as chronyd keys data.

**chronyd_tmpfs_t**

- Set files with the chronyd_tmpfs_t type, if you want to store chronyd files on a tmpfs file system.

**chronyd_var_lib_t**

- Set files with the chronyd_var_lib_t type, if you want to store the chronyd files under the /var/lib directory.

**chronyd_var_log_t**

- Set files with the chronyd_var_log_t type, if you want to treat the data as chronyd var log data, usually stored under the /var/log directory.

**chronyd_var_run_t**

- Set files with the chronyd_var_run_t type, if you want to store the chronyd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux chronyd policy is very flexible allowing users to setup their chronyd processes in as secure a method as possible.

The following port types are defined for chronyd:

**chronyd_port_t**
Default Defined Ports:
: udp 323

## Managed Files

The SELinux process type chronyd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**chronyd_tmpfs_t**

**chronyd_var_lib_t**

/var/lib/chrony(/.*)?

**chronyd_var_log_t**

/var/log/chrony(/.*)?

**chronyd_var_run_t**

/var/run/chronyd.pid

**gpsd_tmpfs_t**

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

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[chronyd](https://linux.die.net/man/8/chronyd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)