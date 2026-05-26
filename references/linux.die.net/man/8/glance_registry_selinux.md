---
title: glance_registry_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/glance_registry_selinux"
---

# glance_registry_selinux(8) - Linux man page

## Name

glance_registry_selinux - Security Enhanced Linux Policy for the glance_registry processes

## Description

Security-Enhanced Linux secures the glance_registry processes via flexible mandatory access control.

The glance_registry processes execute with the glance_registry_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep glance_registry_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BJW5vQ3aIm_fAEWz0iG-TMV5fnne_wSU5xJGlZLKdh5gb6xi9oCq-yzryf62ToXN58C6kYWy6eQMYN4sRvuKKqCkssJeF6HkiPBap0E0ESETbDFPA)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsuGvxI1dbZzf3jpSVpNWdpH1-50v4gd3QwM6_wZFp06khMHNwo7rdB8r4JddoWGlRdER_A0E3qUiJcMoXfaOq7XinaRFP2Be8FGqlldBSidl-FaEieoLJ0EwITLRFDTz544HGil94Jb8bq-SwUbKVhaBzoJnDuQiPIhlgsHMECqgsiU7BjhBxaae5g03CfwKJACjmAMAfvUs9xMY1_j58-gbkiVu8rhx5WolqaeLcLS1jEFh3h8xyDvBvrmRTvEGZGy6nxahqoEj5qGQR897dtM_S-Ubb5auzsx8yfOyN0bU3lShxlmJjXY4oI_yKfvud3k1hFUAtcBZej0hwtPIUe72j0JisO7EgNLpr67sAqpVw3TbYRwGWhlFfhAPNNohfUHEZOEr-C-oU-sokNFb8IXIl8-IvKazarTapSkLAj3hXmlCNLGBkJhL9DAwSEzSrS6ptjbBXIvVDa1ATId6tZTi1WUfJYxAl4AhEENL8Gdmr6gzvon_O1ZnueBTo3pqZD5XnRXAQx_dsJEz8VgN0i650-rYMU0jHz54jaglWeOplbWeR39_tcdoY4ZaBkbHMQqjyfsk4ILtUXsppvGtgdBEg34WgggyQLlArdW9arjmB2gxxtlYG9N5TsQiaNYrPeKX2N9YSHlsRNPX9nByvUe5e0fVvQwgUyDzPa5sK8fPpjrcDICnNeS66h04K6ZBlT76OeTklZxn-WpNTg5PEwmf4QGQER9gPVmsKw_WggY19fvtAixwUvTxGzO3uCQQff7_YiyppJJZ6U4ezOvcM5LZ0rbii2Qg-PsWOBGfOCT2Hq8Jzdd56GivkjGXjrMYEXVa_cUR1uVfEj2qby897k00A5Zt4VyK69vqD5pYrB7iUrywHzQhT1RdP33l9kl-CMtlS610jOZrYvQ-BgvtnS4uUgqR2B7B0Ed_JHMOwmp_wTWbdnG0iL9ajyqQQCXnPaZt_hA6JYYKYyyVPn9AL08Soqk-_wyXZAOEuu4J2sNPBtemnSpgDVBxkDb0x3wOGmLV27xnHrmM7Dawr1dmy6fSPTOhaz_jOt5S4z7_HPThEGZmpzAwuP6N99EcmUerHm9J_XngT062jrI1vlPK8yGWdQB5QvL2JCH3TIuBDym36HEda3N-1LCJDOeDG_uFpih2NqBAwGD_FY40gDZfGMonTjZDPrhvdD4bBbdyiKHdPW5Rdf4bJxBBZDOQPxJPXpdU3iWPr_4ZKAlikVjvR-tFGPyNk5MpfBNkAGYTnfsAOYrJRryUH-JRz18aTEhxpvqFJm-EXCHhcHenetl63Gu5ByvCBW93zk52s1Qx2Oh5o6z70Aai3KAY99a78vlbHyHBU5b69C6rxvMkyEPNSEZXUOeFQl52yDvL8qcpgJEfxb4_Vp4pwbKdbbIM7A6twbMbRPcaL2xFg93Yn0aDAVbdAOa9vgJe6wvaku61OCuGg31X1J_lS5Y0C8RZopPlj7RCR1Di-fWR8pnf-L9QpgluW00tIoM4MzufZRny2sEG7MaknjV0vgX8gUtb7ck11Ceig7DyEpNZ7RJltkVLJ0_5M_8XYChZLyqsf1w9nEtm5rrQXch62Ot-1jB6dia_EOYjA5VCXseABzVXaTsKypDs3jVYirYMiuYfRomxniKr2BnoZF4-624btF9JdvW1IKIWROeGUw0ugu2yXb943KjK3PjRyRZnJOukLqrx1B4ZDg&sai=AMfl-YQg81gqiqqXcDEWyRBUYyUqLrEV0pNVuZ2CLB3kvVhJ58ubQMrG18Auk6AU_DErkn9R9jd5fLAMFoBxDnAo-ryN6CCvRLRKYfViQCNGS0eLAnaGCjN0yELNNDUIXiIhBjBeiDzBwhMJ0W8KG7igIFYv5nPtRK0jq_3UjjEtwB7IJZOXkpatsx1TsDc-6wQv-zdDUZyGv-4MZauMgYQSHQ4uJl9PBQHyf-FtHP3chjp-Uc9eYmvMKa7NnYI7Prfzwi071LQHr-Ac_FY6z7f9SY-_uBhRaMqEoLlh2s3nQgikTw1av_nF5_s4yRhQkWYIiZWeAYbf5txqt9upGDYb5Ye7af8nLylpC5fTHDHt_FRgkPYBLOqqkdgeLjCI0GDgZ3StNSaroIFqW0T64J0jACX2jz9wqpzSYKhS8pa3kOANcBpno5IQMbRYT1qRHvgdTHMYlnHOy5tUilYsgEimKzD-IbvZd5lpqvmVQd3RRwiu236MH7GOA74QHNRPaW9iBJSQrMSz35FJD7IBv3mYdwpDTGGie0qC_VrJAklY4e0rABbJxauQ8eILJFH0XV-Szh6m9qkn7MO2hhp06sWlnwUwPJpRa8suQwAfAKe60DFat9rfHm5uCja5ITrqfnZjwk-0nTAIHf8Ft0mDtoH3kVGcSQv4N_tVu88kqMelzdEheUChS_wJi5PqvD-K6JSYtCMsaI3bBVCaffhQTcQB8mxT9IWqpJGXEbpF4uMUFauHFY7V4zhChX2-5oqv5oY&sig=Cg0ArKJSzIcCehox-AGF&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXEdMYul80FqA7EAoEm8llumnUtEePIIuKzB3uH2eEmpIFChcBE9h6PUpj-mviwkBRAZ4e4KmlNLVrrHdKO0NXMSDKUgXt3D57vs0z7IxDXYAO-4kuZkrmaSYFlMc3qNtkrUOlgbnx66mLG-be-Hd0sGmlrcfHbb8D_w2CfX45HB5wq0wfyiWDEBT4z6b5cCmFMIaSj3QZsFGMCp9y5SNhOQPlpAkfdrzhfqnTQN9RxMMRoge3gte_aiMrzC0WBIEDA2nQjaJb9cYDYxVl1L8Ec0l64ys5B4uHhwwm0ddJNPetuN_M3JahNCxxBzQOk6uMPKPDAyu0L7sbmG71K2NuYvsgrlKCi1KxDz_chv8-U3bg03gxJ9drLfoPlGNgwqBJaXABtDkBt7wnK4s-AGRX2AJn1X-t5GyT0m-hJE_qfZ4Ta3-1pTnOovvH5yxOVCIjIGNZPRxUqHgspyotVTE3bjPW3mxlqdEQx5gtr24N7Aa22M4yK1H2sVXautyRrk9PYsx8biFwS4AGLqnBOFWme4G5KbwRK_beJ57-TjKIQlbO9YexycIZ88cc3fSynhQz3rln1LZYg_NMUek4aiocOkdvkfD0m-QfCKQdfiU-tXbFC4e4iJF0wQZ6HkUNOz6QVnDN8Pfo2c6bQiul1nnxNE9J_Zap-twVhbSRK1Tl9TwHB7YpfCHcCR9ihMFJVoj4W7QdYIENkcwL-DmVB_QU2hVWXF2c1YFdZrTE5D5cm1Xp0SPrLR9WLG1HAs0aZQYA0snmwmSjLpqRTi1MDtvCTRC-NziwzznvsABwokVOvGjUWNxGmpmvlptqBXhukgwhDDJH0VIXE74Ac7WzZNmetwcHTH8X3KAA1riZQ1Rq0mZ6XW_yx0MSjQy9uddDFPacso8_jP7g03Kbbiil3-JOQi-9GcY_Yv-mhZ5MTzuDmbmRZuxem_jdq11pNhMmIp-IeodeTLSyJxnRJy4cN_1aZvywB1-wvC1e49KZiJRSiu__AulktQ9nFTp9pTpo0JndbyX6h8z4Lm3YViaGZlLurYVC85rWbIhLzVQ_SRAj8Xr1fQMXSf_Mal8iDn2mXCh2FHMU34CiXA5zBy6LPfx5WSevVxMG7ZyWYcvam7Q44QEjKQLyE_yT-ty84TV-gzCnGvRdaL-06kJ9siPLN1OURQNnh7X0KbBE5wEwtbziONOeZ1nTXjAqpt7_AqMdWv4Iob7ZhaaHOeDssKCSK8f0lYmPM3R08U_yqlHBi1OjhEsrtbHWytUUFa9W5lbVwf5bfg2E5bDDOw7gQ1DJUgDFthqIjBSRC5L0hQavSxAbB10nPWtdTsTztvzmaYTS9GHeBPIP2XyXwjqkVV2VJ7Vlx5BINKSSmT9sP6OQtCz0bXzyUEMsChq6R7EDcFT99oj9iKNUDzZXc3RCVbOQ_BzpxxFTOEdJgwpo58FgNrW3JJQ1n94snZalYc1eTICP9XyuXvlJaXL0bi23bUKg-j4_eZprYmbmdOsU3_8vMO2Ns6V_YDQ13dHBP9neHO30o-KmqfANnN2yXk-ojF7LSa90SHd-2nTsnygOjlP24nA02_7e7OSwmPTUXGg62Ed4_kHwSzDp2ByNtymOyjHkZtz8Eqy7okdX45pcTqvRyq7dZKEPUJvgviKeox3UPTxMR0vtkHiDM1Wj1v0rXBNlm7rmbjMZzrFGHXgygJRvVPTbrtFcnWZoLZ7s1bBoxpBuyWzzlZcMrfeSyJT_s35ZlJr2F1AhvXpB9yH9TSFWMY5_HxqL00KRVWF65NlOzxbE4hkXyC0jL7uAzHVo63nbScAGzXFnBb6kSZbk7k--1vfOrTHK9oBmw9_h5vCTn12_KWPfBCltLl_17CYDT1aB6MFYZUO0kaTXSHs-cQUWSeJ1Hw0uAmfkW34GaVTDG-8Ee8VECf0w-ftiXhlkoQnQjtF9Cit5Z3OQxWQTiIrFvHcE11WWpZP70jU5MzNwNVz-vq29BoIJZS53wlEiJkIyJ5ObE-wz2RSaU2PiV-kn61Dlp4W17VFBvnRMJxWjUNpCYdWduQ8nG4YxEB0mm1A6_V7p7-pArxT6-abJ2GHZiSuut1EPL-nM-xOR7M1hu8Sj7rWHQGotgChlUzrBRpwJrB_iWFTxgWY5iHw6opIRxMSMQaHG1D4uUWCmrTTv4C0TYKWYj_rubW7A1Pn_qPXi6WGAGMKn4CwdW4x0b0yPrgS7M1Gv4yhQ0B4K-0HPSiCIfnnN4pjTTRUh01uUp_pc-VVVug0M8yQDlSkz9Qv_Bqc1X3c-l0ZPqvQhddRgf-A0JwzJLwI4qbknKP7fc-9-4FlyPGqj1MK5dPQ8xJJlANzJ_8HcZfber4MnrGdYbXCHkHQusndXK)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRJh-4g4gij8g3kfbg1VrM6LilOWVyZLzz5QOXuMesNOAyWXbC99noTwmshfyH8Zi91kVgrhkwi4xXNxTYSm4RaRj-hnQ)

The glance_registry_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,glance_registry_exec_t" file types. The default entrypoint paths for the glance_registry_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /usr/bin/glance-registry

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux glance_registry policy is very flexible allowing users to setup their glance_registry processes in as secure a method as possible.

The following process types are defined for glance_registry:

**glance_registry_t**

Note: **semanage permissive -a glance_registry_t**

can be used to make the process type glance_registry_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux glance_registry policy is very flexible allowing users to setup their glance_registry processes in as secure a method as possible.

The following file types are defined for glance_registry:

**glance_registry_exec_t**

- Set files with the glance_registry_exec_t type, if you want to transition an executable to the glance_registry_t domain.

**glance_registry_initrc_exec_t**

- Set files with the glance_registry_initrc_exec_t type, if you want to transition an executable to the glance_registry_initrc_t domain.

**glance_registry_tmp_t**

- Set files with the glance_registry_tmp_t type, if you want to store glance registry temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux glance_registry policy is very flexible allowing users to setup their glance_registry processes in as secure a method as possible.

The following port types are defined for glance_registry:

**glance_registry_port_t**
Default Defined Ports:
: tcp 9191 udp 9191

## Managed Files

The SELinux process type glance_registry_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **glance_registry** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[glance_api_selinux](https://linux.die.net/man/8/glance_api_selinux)** (8)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV76_-qhg9GTx2fNPTNVU2q2O8zI9xiBKOkHNf6v8JVtfoUmYlknmckYtTEGa9yN74ZwWiqsxjVPOpcRNzz6OZzdNED3M9acC7rpkR5QqhOuIBXNlz2KdW-JIJIc5uYP8uPTYdFEvg5TM2tlt6njK_FFiLpT7usFF2pTaGd50UDmKuayFq1FaLZO4CVnRqE3BtjdRCNy33WK9pc2LRR1PINxpciKo_XV5C8Do-wDrVrae49-rR9hS0nhRKTk0cZKy8X_3mch_HK16fzBd_VUGqb8XUB3VrgdwWaAajwBJmy8aRe8y-WfW7TjK3cQibob3bg7uIo6sOHaDzzRifgTziY9kg0J1YosesrCxWWOm9P314Gy8wYFB0mPsBF6n8Sp6wQBK6vQuOweCGfYXhReBBXBfSFMIjhq9RcVmyPCtd32HRItVZMAm9tzCriJ5A4xqCGJ3hqy9cZqj0ohlnjn_L4ChxxubOzFpLxlGpQGWMMMdLR-gmaPLl55W1JdEXi-v72eHRU-JMGpVGSa-AaSgJSj_7TF4r5_mH7eLaktJvlMIwN2RSDfNaq97fuE2Y85gVduzwJnYvo3fp8a0yAwo7Y8yJEAiemv7ZrXGktwa5iZSrlJARIgmCiXtX6QAPT4SzI5jUgnFCxMZ_cIeD0of3FxJ46xQjLPu7aAWbGFEnP8yjQJQvJgLS1T-Oq-EiLZgG9-aFfXFQrpu0yNXsHlQu-K2P-GhNXhVyQaOMXVGTAN1KNZfFCNbYFIiLhMhVwqCFb-sxNAW8nkb_K4cndrW_mJNu40-OAUrQdCfZouUfFGhJX2tVr_f8Ce3ahAfouUxfq745tvtX0UMzgb0h05D5af_JLClR4igXviAmw_JiNZEFgOGM_o7rJpeEyzJyDVBpGcGnnanpws4jqrhhLH1hD_OmD5dKbXaZb1ZXGnFQ-50vWls5gK0g9LcTE1oJdF2ENYVXMEIW8aawzVx60DhePxi3z8MUjiF_AmmbuDyTkJLf3mEqaTUsOzfgSfB2N1a3xDNPLTjxAqQ6w6kUcmqHyyUBSAfyzoBtMSslWlOxAlGX0Z_6I_FibBeMXCgkyQS-dVIizkjdMVFZl8brf9h_WZiloYVejoBKSHrpEQZN0sJFcMLPiq_xVu2vdUmbt6RxZ69_ZrC64bcv-WxGEZmXKu37jXCwRLK1YFicyuX53K6RGV26AKDcD-Uo4s7chRv1v94uBsXT2kFIrPWOfFFzmWtmuM8L84xWNsB42qhuzY0srEsg8AhGRoRTn0lbXFANvGoI2-9MF73weMHYzU6kArswdQTgjqmiGyLvMgZA1gHrjc4yCP1c6FsLGNBYDA2ifM1R7qmlvBjd_Z9K5C0V9Mw8kjaGwwQvDrM0eXPZKJWH_y_vUAs4kr6CRS5PPQPue14UqfOJXZznJ7b1KLmgS_qPUbA5FBHIDwrWc-osGjzQS8NfeaYqqgajcY8fJ_FflSYfCZdm0TZks4s8-VzM_oJgtCxwb1fbVU2gyHfrBGZ2FDTSXiaOZy5YGcVL8-ltcIZFI2tiv8FPzoel3tO2aY9tetwXP_--bwQX1L-khHGRPUEdOWDz2UTp28if8V91zWB4Wy0-sMsymCITko1SIXi3XUjPoLl6608mfH6IOALZ9hHFB6NNE767zyTjrRXH-3DRozqdQncBBV0UIdKDl9UyEyLUFLhm10B_-4dAcK_AC-jMDRlXsmNP4KHfTFtdloQZPsaKw1nRpcTIBUPTNR27VDIfiWFnluAX2L22-17s4HRrJ1L6TBIjJffQnTgvOCfB43VeYaCD94DH-Ws6LkjiAq_j90U1DIpVO_VzdHOoVIcSo8n_JLuOoWSo32AVnX6xBPBU2GOTrFxtSWkhmTXy6dr9w11J3kcNQ4fEYLeYmTuJhcOuumPMXkk0jSiIKSJzj6HZcgFblUJ_h-fgxRlCxj8XeJOVENTd_M68LehMYqZLX_Z-Pt9N4D3YCxuaH34v12hkfIAWH_1UWvcIE30oYRgvLutSpcmEj708BaTC5iPAf22Jy7sw8L1k3H4MmczOxDj9-Fnc2DleNfLlx-nyU0ZjurMZ701mtE8hWzf7_ip7JlwBVxiWfbqF9AOmxyriKXpgTGRwtdlDJqml2GftunjcJkzeW7Virqe_o3oWjMYizCpFHd0hdLBLUnGisoJ4SX8vkzUTZuVW9P1-AmPXAmtJh_hDw0iNeO4jRTZMr-M0CU6roBUz7PqkNXBo43C6hbgjYY9ehP6ZZOOeWoFPezGOCg86cEbBy9KWuuSB5Wf7PZjBl3NPb1pMnsLlbwPwLM9938PDhckRfK1fptR0f1qF0Mf6erd0AMBji-6lXfr2pMXoQtU3PSD8jehO4rHeWCiBEAT45UUUotBOmoMQbWiysjggpDou-VYcotp4EEHClx0LTqJcOKY7pBPqvv3l1wl6sIa6Q2S3fEPcAUL0m-HEpTFvbhJH6vsRizsW4Kq726Do2oeYnELR624Qau2IKS9WXiVeLADmhOXLx3Qid8KA9JZmHI-OiX7y4cNHstd3jJr9fX-NWoDeEuR8oow&opi=122715837)Learn moreReplayLearn more