---
title: "flopen(3): Reliably open/lock file - Linux man page"
source: "https://linux.die.net/man/3/flopen"
---

# flopen(3) - Linux man page

## Name

**flopen** - Reliably open and lock a file

## Library

Utility functions from BSD systems (libbsd, -lbsd)

## Synopsis

**#include <[sys/fcntl.h](https://linux.die.net/include/sys/fcntl.h)>  
#include <bsd/libutil.h>**

*int*

**flopen** ( *const char *path* , *int flags* );

*int*

**flopen** ( *const char *path* , *int flags* , *mode_t mode* );

: 
  ## Description
  
  '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-C1eurKRMxa7-JPZ8NvyfmRACQ-u5MoWFes8NhhY_nO50mZUKYd7ENya_THEYcN-XRZjugBPAFcRUpAHaJQBdThpR8h3a4dd_TAMv6_Js387_V49Hg)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsv7dpf6ZwPJFwqldj8xa3NIjOO4_QA9ekkvUrcylxvVDDYU85VaNZntaYwa15SQRnOvgZilyWNEp9fuKyB42HeUawQFbLqmXmaslMXCqYfcHn-h18NsHJvBNQOKgaIqKBnu40IpgtJu7wArosjBThlxZfPhQ-lUI-SSyhDG_SDWWMGEAU1MgsNkN6bSSD5QbB2D68mErKFVTz97BNSWcLD_BX_kpb_IhZljVcfG26yqPWdJZcmsuRMho5_JM5JPkvPnYP61TjgFDIwFsXKJuTJGt_sMbBuK9owB_ueSH1c8Z40cvLnyKDBC29ZpJUFTEpTkjZWBL_p2h8_yqKMJx-JAtuLsrKug82znlZcn-NyKFg1dSA4SYv2kzyX8VbiD4TGnsvjh2W3Gd1u3TR61atBaVoRyTjoGbFkrbHpMeTx8wIFGdsyKBODaG6G_fwO9MbAKRHfGF8qfmOZ9Zm2mGiQjxmTNuRYR6EWFZohduimY4003fyXtllWYCo0rlSB-lq4J1RuU0GPWeLS0kBefMIIvB8MLx_2ieeQ-Uyh99o7nM1QZeY_wDzxqoU9WWEAaRXVcyVVZrJ0WOq69jLNanPQufmsC-zg6RA0XrR1bfegTWEwGkcxIeFTj9ztt-DkUBLPxYIplj7aFFSfe0jd-1cxtkhEMT7gIDtequCliDNU81LvqmG0lJ_HLFfq1R9jQtrjMeRR8CGCNO9QHJhdHlKhhQOCvYUNTj6E0dQT_mgP1ZtqTB5KdNuhRLhsM_5OU9_S66iiFHFmBEgI7GS-4wstzKXUS-QwOLzrwYAyi0XiN-bqpJUn5DHYNie8ckG5xMO0ueo4BoTdvTXvYT7dl6_3txbTSJ-W0x0qiNuYU3qg70kFcNrTNr6aJkOd9xJ9wOpHO6VYjTDkFANRgg6zG8EfPoAqccPcx6LGtvVfRM_8Kff4DR8UBtqjMYsBHU5F_u4RFBj6dqLHVGg3Kqi4iJ9iSC6-cI3he6gVSaHlnU0p_zgt61Tzq9DZE0tpLgj26I3wpAHfl0QukW2PMZjmz32rUF_EJwF6IaucNB355guQLHgS_7sNRdivu97VuiNKSk1P89GYN0Dmc7dJMHZFUlMR0zGDZXIvXrYsONv3OLXU32zt1O7H9EEUu0-th6jZX6ykGrDC6jJlbspuqh5VeRT2jq5gHDCiSN840oA7eYoC1OHdZesPCgMekXrKrregbhC8Ca6xOsZVa-q67LsGQXQ2FZIiOaaOZNorNIPtuwl9G96IWjQE_AlB_wXgXKhQW21VkWg36OQbDWCbPfyJ1_avZxVgKhr-ajbyBREOVRa89o3prwsS5knizRjXM7JjyKmsaUkbKrJOsCnub10LEpHkbGKHvJqUdUCzJ2gkzb6lIcV2qOkb-agyLzzQuK8QTXMTZuZpXE0r6bGrNxEHfFG6U2IMndXLNCyRTrjC2xNGqQRjdiKPdxokjqgHtJ2s1oa6Q62rdOqC3letiUA_zyI-ytZshK9MtFRDJSYtLpydomdh5QAuI8ybcXq6jRudLbwkGfQ1tDQfYRdIIPVsDOnGQoNOE8sJTaEbJgInMajG3CRsLJxs92GwXhL_QHfKanb_6noNevy6tvu7Bv6b3vurzKOEUTB0HV9UV6lWQdg&sai=AMfl-YSPzexrOOz6B0zq3YCyl0a658T8lIjChGq94c7F0dwuvoO-w-K4odH0NgWVw3s1amP9hHwN_S2Xyc3jAtO1uvCddBP4V0Cr47DHzl3UFTtWd_DPtu2Ubi_QiJTrhzz4BheeIe1Qd_32pkLPu_QhG6S_tsL1QWs9LaybFB9pU0u2M1zDugzunwOfpWrbbSdRH6oNJcVHodnmDH8uqeEPCnDRHUp2znC1pbFdfw-IOTn6LUURK9_21TF4dkxa_lFcDDBH_m_rvDij9FNb6Y6EG2yvIPB-VEKoXOSAAo_eNKjQqRQG0O0oY0VxB417785eN1-viWTSuT9qMrmuAZt1PbRw2MuSej642XIKAWECdwCj2RBfgmwcIrWiTvAJPBkWa6FHWu-XS5kN1mcdqcI8bvLuGw6hw76KbXrUSHWunKFst8VFIQqKGzzjXSmpfWVGq4ABOObMGjVk5PtzMYsFnf1smNnp9zNAjlsq_VR5vvp5CoPVsSsWvM-_Gsy3RioAj4BCy_4CyCmFC5-6G0JVN00YWK-if-vy-EHBAoKumVtdr54RayvHe1Lft_jZreZRJyzk_AjyqfQHRAxK913C7g-OnyCm9D6LYUKg19BrDuhUX-4ukzojYU6LzmsO_B1KQk0rI6K8fE3YXtLTn--oSvlJwt-KfF6MPg3z9nPyH2kae-mC87h1Ifh8-o70ccjHRkI101gPN8uBO00KGdh3C6wALbdscFm7CXJvCMtvVtlglVLmLMz48RiSFUYSRDPzI2Q&sig=Cg0ArKJSzPv8l5Vtf1KG&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVLgqmir4B6PtpTebs1LgHzVKweBDjkdn2Jy5QeOq3NtT8EHQeEZT2MDmX43AYAUncZ_ItoCV_lgtx4-T3_EEurWG7v43zbBk7W1BMuwNnQdvq-PfhXzI_Hdt5ft0EnbTKhY6rjq7V9XD8rS77oeTr06TAJ-EJZiwG2ERu8wlgyPVzRozwjcIIK1LBahmR6tK4RUZa87rUvZLEJ4-U58dqkcGMZFnsvpBShW39HHP_WFp-gp3kGpCE0PmTEtVByLolZJnm3rQcBfik4oYLFbbmlMYTUoZa0uZqHewJL7qdrtAIqE0_TEh1KpQ_U-J4NHojUWjVaQm-s5QeOnoFFZF0M-ClGASxCLei5l6Hgf9r0SQGDOR9AXjG0HvwjP1xgHWef5UsDRoTDakH3dXW30iKeW5pNVt1m8IrXNkixuFkf7ffR-Gdt1p7QoT16BlIOI6evp8KRb_ikqrXVc0TrUVdq2VB5ufKiUPJwqV1f3VEI1PGvQt2NalyTOa9YLsGhmboDE8-ZTCVSltQgg8XoNRhWDii0IvvFZMKsdkL4Xn8ZdK6UZwn21t38lTwePKVgaxN4C_495TDy6XffwzvAdC0vww1vLuDBeUYc7lJELYA1wyJbkvQLkAlFARxK8Eh4JBtB2Q359Y_NggKdIC8pRNxpYacrtT83RYKIqYbOA4aEW57SKzJBctE4Gz5JJMjMXzks5IMv2k15wSH2xnRIiQtX6IZBs6OGpyX3XT_TZnGiu_ksZ0AX93YbJ1FnOD2ifIrqvRNpZ2JxuHoa5-RDiUHKTz9zv2hhnr4vYKGpASY9armQpnbP83Vk-cfiWP66yYz3nSdJDCnSyv9S1lwoVB5-zhJ4-58xaMsrkkvSD-lX_Ys5ZlarjuQFN7su30t0967ggXM8Qq6dGjIC_mTWDRM-kNRq7mjvKquy0Sd0n7j916N_YJOwT2ogtHU3Bvrcr5jAYIGaprCUb2-fLY3BbJEAvUoZNUXmrtfN0T0SiYCJTw3B8Ly3dLUqJWDq1tF_4VE4Dbw6e1ev--4PELOpBOQYsRGdfcAJxj22X-gH4vSkn-uZXMRVIjt3ScwTynndTxEux1LQ3X89UYEmr7ckF-FUMLw3_NvzQgly-ua5ZyYtV89kVcjAGpMugkef9MvuKV-z62YWg5V8I4njDnQbY2j1F_juj14-UmLgzilk6RltkSzv1Md3xA3XW_WBZxGdtijG1S7CzehaGdccPZ6-U2W8df2uYtTy1GtRL736wu2hRaQE1DbHNJXGPAiVEa7V3JP3L0FERew_nP-xdI6CrlvLm1yrgYwfwC6t9S5D1dhmsrUqiRvvIEeb-BmlbjEQrEpF02VcMsvJxQlM1Vxh_sC4shomj8SmLv-g0IwJTI56r8u3SUVLzDoIThx21wJRgJ_Sw2af7HKCOOa_F0b9EvWG6n0WB1EV7LQdDPAVMaPkHQ67OCZKVDe4oCWrdMygWEOLPlBSIGcPhc3BTRg0atesuZbQPrWp0OsaW_zbHabso5drScKRKAni_dnBDP7nTNXk2RywJRwKJF_QLL9EQ9i7Qzn4-HBk8J5D7Uhe1CuIXC-AKXutrJPfFl9XzRciEFjwbl4nZpHxSmwnmQ3YWZnHkLvs-wihGAQQqsd1vkflXjPOTwf5ds6vNxTBLSiOSuXWMye47v1b4FgAuTxr78cvi1iW-IApZE-HaXwV6uNn3iK8fVK762iU1ir5wm5UhqmmZJEBJhoqMx3O2WM12IO3YgIWMFStsl2N4qRDP1-cDkCm83-XfUZ6jcVM68-eJ56bfpZ3drz2KISE8vE-ArFD5bI_24zphXx-m13YQKvclRaglyq58qy83ccObpoPLI9mUW8mVswwR2OtP6h_5C-POoIef7FWEYuIRzZEPQ1vSLkYbGHKaN5TWJsYTWu9GmPszdMGxBI4qNVSdMO7iAuKEty7uLL5eXFEmq6iW1EIUssaK-qrfYNriny0igLTPA4a61aRLgVfGZdQi-xpwSx3OVp9bpuhborQ0HwC5MRe8gkFu4QSZWNw903kiHB6GAcTy7CStm6i3JWexyNoDKEqLOaj3AJ6S67AugCOB-NtaO2WFJ35j4UgbxiJTbwMzowm0PyTWPdcQypcXb1X7vv3X0LeKUzYcdtdkFKO5QHwu0tFMPHgmcJR_5BHpzqznRAMasp7XylxzWIE7kj95p50RsOgxSIEqoFVlLC7foxfZhC2pYzExxY6zp2LPenT6JmXezDR9pzPIAENkOQ9JprXoTEhYAbSM8zLsPdnzLJkxszO4AHK8kMIkyb8B2VKJjAn_g)

The **flopen** () function opens or creates a file and acquires an exclusive lock on it. It is essentially equivalent with calling **open** () with the same parameters followed by **flock** () with an *operation* argument of LOCK_EX, except that **flopen** () will attempt to detect and handle races that may occur between opening / creating the file and locking it. Thus, it is well suited for opening lock files, PID files, spool files, mailboxes and other kinds of files which are used for synchronization between processes.

If *flags* includes O_NONBLOCK and the file is already locked, **flopen** () will fail and set *errno* to EWOULDBLOCK.

As with **open** (), the additional *mode* argument is required if *flags* includes O_CREAT.

## Return Values

If successful, **flopen** () returns a valid file descriptor. Otherwise, it returns -1, and sets *errno* as described in **[flock](https://linux.die.net/man/2/flock)** (2) and **[open](https://linux.die.net/man/2/open)** (2).

## See Also

**errno** (2), **[flock](https://linux.die.net/man/2/flock)** (2), **[open](https://linux.die.net/man/2/open)** (2)

## Authors

The **flopen** function and this manual page were written by Dag-Erling Smørgrav <[des@FreeBSD.org](mailto:des@freebsd.org)>.

BSD June 6, 2009 BSD

## Referenced By

**[pidfile](https://linux.die.net/man/3/pidfile)** (3)