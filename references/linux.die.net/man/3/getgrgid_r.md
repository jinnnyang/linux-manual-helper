---
title: "getgrgid_r(3): group file entry - Linux man page"
source: "https://linux.die.net/man/3/getgrgid_r"
---

# getgrgid_r(3) - Linux man page

## Name

getgrnam, getgrnam_r, getgrgid, getgrgid_r - get group file entry

## Synopsis

```
#include <sys/types.h>
#include <grp.h>

struct group *getgrnam(const char *  name  );

struct group *getgrgid(gid_t   gid  );

int getgrnam_r(const char *  name  , struct group *  grp  ,
          char *  buf  , size_t   buflen  , struct group **  result  );

int getgrgid_r(gid_t   gid  , struct group *  grp  ,
          char *  buf  , size_t   buflen  , struct group **  result  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getgrnam_r** (), **getgrgid_r** ():
: _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _BSD_SOURCE || _SVID_SOURCE || _POSIX_SOURCE

## Description

The **getgrnam** () function returns a pointer to a structure containing the broken-out fields of the record in the group database (e.g., the local group file */etc/group* , NIS, and LDAP) that matches the group name *name* .

The **getgrgid** () function returns a pointer to a structure containing the broken-out fields of the record in the group database that matches the group ID *gid* .

The *group* structure is defined in *<[grp.h](https://linux.die.net/include/grp.h)>* as follows:

: 
  ```
  struct group {
      char   *gr_name;       /* group name */
      char   *gr_passwd;     /* group password */
      gid_t   gr_gid;        /* group ID */
      char  **gr_mem;        /* group members */
  };
  ```

For more information about the fields of this structure, see **[group](https://linux.die.net/man/5/group)** (5).

The **getgrnam_r** () and **getgrgid_r** () functions obtain the same information as **getgrnam** () and **getgrgid** (), but store the retrieved *group* structure in the space pointed to by *grp* . The string fields pointed to by the members of the *group* structure are stored in the buffer *buf* of size *buflen* . A pointer to the result (in case of success) or NULL (in case no entry was found or an error occurred) is stored in **result* .

The call

sysconf(_SC_GETGR_R_SIZE_MAX)

returns either -1, without changing *errno* , or an initial suggested size for *buf* . (If this size is too small, the call fails with **ERANGE** , in which case the caller can retry with a larger buffer.)

## Return Value

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=48953425ac583fba01b7081b40109ad6&acid=30919&data=z9_Wi-bBe1kfHo7RVePUkRvQg-FFqJjV8ewArxR9oMP89mnIsS1F3yT7sy1lkFZrebqljp2hoRhy93puXiiZAjH4mPdSjqWnXUHMAjj2PvE_VLtrOI0LavQiTLMVeb3dM1JCEjEv1KWw9L4nWmpj05UpAqrH4iwN5ECp5F9KbUJ3BZS0hdJZ7eXZr_qrfCrwwZpFhwkNSvpHNfnDTfV8l1tdhcwclSGcyt-v4tDvGVBacqwkPhYOKbMUeQBVUb2QWucxEZhdRm4OlWmq2cfSrqOX0zRsghi-L81nZv3GrVQGNFtidJVKuEV_CGGXb8tUhGSR1tKB-0qC-o7_s1JOeR7bRhHTvZ252ivFRIj7FtX9dxPoN-GUlFKcSvT5JDh9RUoYink1Ch5XlRGcGAQit-gKBUzgjlKe3syCoyFv9L-VFxAwW8cBAPnzjyeRZbMknNVnSCbG8IJSaq75RwcGtb-P3XqYqLdkSVVdPKzVEUoPIwxGVQIsBHFB3KNRhLP4tY5ZItleZN_n9FSN1wWgYdrFdJUzv9rB693nYOV8CS8S8w3UrqINWNWPh3wuw36WQXzAQb9xJ5S-X52DAJMHR2xSsMNmHmnqI_s1LhaZR0jvzFGmHguxnsCrqozv9prBg4ePRMaomOGoJk32-NkWMvg2FdNS0_U-DRYapl5EBoGvjE3ete6O43YR6b6AHYStyJEP7YxmixwKJzo-S-JkfnP9HNCPYC6Yq7yi6Bbga0Huk7HydXq6znlmaYiue6AtdpE5Ikr4ehqR6YiMsB_F8hQH7dFH27QBrQEzvjOGSs8vGQ4PY0yoqxZjp9wZQjd2BiIJCcu8yaLdUvLGeLLC3176UdJFMIJpD6ojpA9LyxX9i8xTS685Mxc2bO32HcIk5lgSZCm45mkIKSfS_mQhcjdx8lRZUnp_1Eb5o5rsly0gEmae1LcwYE6joFrQuaprLfDue2NrzOtn0-lhOFlZcncbKUxpTrL09VvxpsmIK7GhnBDZEpxLUEXekpU7UAw1JUYzO233oHUO_3aWc9eh_YrWvPwlqLc6p52EoUAVrsZktXItrzU1ofja4teG9tkw1MYxMBJpKyerPHlUUuXn8j83RJwgiZAtaEbEkFQExkZPcPC7y03birrJcJlUeZuyEetdBKjZKOGgO_Ct81YBvg6ByfXqnVsdyQkWVbLDXG99_FyNxwSVu5IL8OgZ8My1JGK5PzrT3Ke9labzZM04HWFm82T6v27VR6jdsMGzSXnZ_yukFXVWqjgrHAUjnFW0yvKSMBV_--37tjz6wGnmw6jwB2nS3boijCyzHC9X9P_6yoxgd0iJlBOpcdlsi0CVGjpZD9DnIYZjZ4BvdrAXPUcd-oVEBSsZ2DJ6EGwkCYtVvIl5y4lK0VKfxwMKsilygbrf2XvbgP45Itm_bu2oR4YFSKu_uzeHeXZ-L8BobW8RHEOBnlN17gyOveo5VZ0WbdTXoK3wfsGRBVkfKZ8QUm189HPRCR6wNCZhLbzt0gquNvSMcYcC_rgmY2FkZrC1KjvIbtblZ52GykrEh9HD9VqcCCyi336Fbk5TWS9SAciW0CItt6IsqAmKlcIfvMsQQC0SwKJUpKyOa9NOwW2HkknqbTeRIKhiDfV6lOsWhN4D5N4M6Dq5bVHIPK764j7ysXYHYNSa0ztYru-_1ewsZJefX7FVSR2tVCrTsI9f-EAuNHCLpWPeX4NaubFDjFDT_pplWlF6d3NkpuWq1tpZBIjZRih46jZh_1nGpjHFrkAm5Hmna_U0-R7tMFxAr3njtnZSvrvhjFMALhrP75IARLPWTHLFCYrJ0umrH3S50GSA2kAesW0jZjzxVhu5UnusJyLQzg1fSU0r1bksOsT9BAG9xmr--ndeqx5Iwt3f94RUcl6UJ-xm4d6i9ZwYkZ4BtZSCAag4bDe9iT-J5BBgkoUAbo9c76o6xfD-BaduorXtsZqeJqqnSF89ywYbm1eno6HO8hM42EfXnePa0V6kzBeyGGCgCqfUDPiVuprMY6_nKdiP47z4IDzSt5-5R-O7cZ4aEZGuUkq_mq-sWZWTvkzWVz73hFTiLXmWLa1xjYRBFx9LCdH_uab2nU2Bbm1VhEj-xnltbefxpSqaBDxIpCEcHn4xo3W-NWjUErDWGhr1GI4S2ihLHpaq_x4QxePXiujiP7mNjKgtkBm-HSXrElhTmYebvVv2s6CGlsn4YMbObD5uphzAvHTsddXGRIcQktyDanO6V8Bdc4m7vaBzWQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.026952&tid=82&gprice=JxjnD5PbhNxMVLYABeuurO5kjyE4wIB-I80EiKBDFyQ&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCQxu6CXwCaojyG7udodAPmb-uuAyltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTOAU_QL8a8pgqxgqegh8mBv-D8nUXEl-0ZVBP9wiSYOhji5TzHo551Mtr7ox4HcfkEotL1s3eONX78fc_7HtVl8rpz5mqH5lxIViI4d7wyVDAW44A0pIqw9fSdcJ6BW938Qe9-y0-Qdci4ZBJ8j-2soMqs-QGtO5dHlTmhMw1TVRG5T8Vzy5HuTtW5KlcF0wGMVBf36CnblzbWkLBJ5bdIiDSpy_-g_XGhQTHwUVz7wi0fCqmUya4XxnJwXQyiPw3HrJO5zs3DNo0uVkZH0ZJ6gAac6Z_i3MeigzSgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljOgZ3JxrKUA_oLAggBgAwBqg0CVVPqDRMIi6GdycaylAMVu04IBB2ZnwvHiA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwlHtvP9BFDUQBIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_1xEjzdq2XLJH7n_u0_4TXNTZgm5A%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=48953425ac583fba01b7081b40109ad6&acid=30919&data=wof0mX1888bwc7vIG94cDjKwA2zd3mD3LzHn2wt4qkYNEu686Swoa_AG8yNjhw6D6uNTeMuktp1b_bZrbV4AkmGPNFhDv6yX-JFjHKur_wQtVLbTELmJ7XAmGC5-IwcBWdbZZSK1FsD6eNyJgi3AMjxjwtdLlWMeBWN6SnoMK4wDlXVgIT9igTi7dBEzTFeykidRLAdiFOPQfoTJqqj7c3x3I7h2VwMoVoGVluVo0XdYYApNqY6nKlKCsLCoA_HhUZ7uKtIIL_g2g4Nmsp3NnwYxnGZxqsjuEP2rtX-gwFwA7K-g7vUx04jH7EVc_bajWoKJA1XkysR2AQKSY_4iwQxPwbS7pcCk29JBvNddYKcWpf9H9X0IaPXCcGQT2-xE78PmApf6Vw_S4GiSa0JAnYPKU8uXKVs-QyFK8MaFFvUOE7414gx9ahe9Ps4qGKl59t1aaFXxumWAjQ_pNeonXovdfnnIU1aDndjlyJ5ku7CCxzLwtq5jntmkM3avGqNhdPvgUTKTFOH7a0zexuZhxjj_gQVcCtquxNWbH5IgXRuMgnzUSE6zgODEoxWNcKoTi68JOgaSfz5UaOiIJw5_Mhvq7QmtAdE5HZ64OZ289NbF_Umngfx1-r8lp2zKMQIkAFnCneITi7LWzGHQoNxkrghcvfhPTUvmUr8VsfrJ-vHIWCzfGZ9GhYel2Nfi7xnWa8dgDijmIjd8b7z1vmD9X_-G3HNmXVOvshUh3SPw2rWxubY-8yYcSWPmLwfxrPWRCHwc1EqeaoJ0wYvUG-bEnD6rGprpuXpukQ3Q-qovxbko5Osj6SRerFYb65rx9ECDopHgYl5iGArkxgfHJzf0HVsMO3wmK8o1-yYs0g3Xim18HPdUh_0rG4FpDokw9DhOvbSTfDFDXocWgUfehKuerhGnLaZw3ea0eIkcpXncVnhAViaQK9HjMrMPCy5UwfMoKZYOrAIFbrpKTKdVTyH1GAM64kAaLR4GyBp-09eYIgFA6gdTeJRt1txKCKLAMG7j3lXV_UEVzgw7HLUDf0jAfnIV5RqwEOntKONWFGxG8PaKrKgbLiStpLHBNYTK5rGm6G6F0dyUHI5ciNvVH7y98xxRyeQcniGUUKkJK5EnNqoVGr-0F95XXHQCNe8nvutw4i0cDzsOEB6zNcqjIRActRrQXEl-7lkZ6gkXI7ji4u45VPNnHM2V9zKvDRTYdbOkQ-PyOjenrFA6SKx_ZwSMes1Y9etpNpfIYAEnsGFd4UmQhHjd0EqzI0Ka7s2yvlIkZ_r8QDmHJVHR_rkHaNrZ3TPZiMGuO8v1kll_dbGcHcWqBr2hyjgGK04Rs_OVFPc316G1cHmJsqN7NQEOlkZCBe_iN8PHdMv9bDa1fnDbkkWJwipf1uc5Vr7jI4G7o-Vinek2e6jpPNhl1DUMUHGxwW4WCBulJtyaZFLAWHiL64i5jifk0DccHblD3AHCbFpOReUMMxEtSiM-D8HdjEQwyZPeO2w-9Qy39DLK9iTH2D1uEjqGgG07iM0ZVWUj39kirVIFhjOT2HoUh7NH2o6CquzjExK_9jOwxth7nw2-t67x86OrnbHMBo0sgxXvY5FoEb7Wb8Yfc8KTfEd6kzIfrwsy5MNfuhmyhuiCB_iZTckLj6ZpIN2f_RpCppIxqBreEpK94fqgeL-CNgaynKHVV08qRnRpYbAmoradAmKfATbt5Pl-Pz0lNFq5kaHEnOOHLbHel0CdypvG8coqNobj1g&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.026952&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ6COQc65UaFVgGNy7WNKsPVeA9V4gQFA31K0CV16Xbep9QoOvyHHblejjwKjoYG3fRAB8IyJDzzqsr8ItJlJpGNIIYFQ)

The **getgrnam** () and **getgrgid** () functions return a pointer to a *group* structure, or NULL if the matching entry is not found or an error occurs. If an error occurs, *errno* is set appropriately. If one wants to check *errno* after the call, it should be set to zero before the call.

The return value may point to a static area, and may be overwritten by subsequent calls to **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **getgrgid** (), or **getgrnam** (). (Do not pass the returned pointer to **[free](https://linux.die.net/man/3/free)** (3).)

On success, **getgrnam_r** () and **getgrgid_r** () return zero, and set **result* to *grp* . If no matching group record was found, these functions return 0 and store NULL in **result* . In case of error, an error number is returned, and NULL is stored in **result* .

## Errors

**0** or **ENOENT** or **ESRCH** or **EBADF** or **EPERM** or ...

: The given *name* or *gid* was not found.

**EINTR**

A signal was caught.

**EIO**

I/O error.

**EMFILE**

The maximum number ( **OPEN_MAX** ) of files was open already in the calling process.

**ENFILE**

The maximum number of files was open already in the system.

**ENOMEM**

Insufficient memory to allocate *group* structure.

**ERANGE**

Insufficient buffer space supplied.

## Files

*/etc/group*

: local group database file

## Conforming To

SVr4, 4.3BSD, POSIX.1-2001.

## Notes

The formulation given above under "RETURN VALUE" is from POSIX.1-2001. It does not call "not found" an error, hence does not specify what value *errno* might have in this situation. But that makes it impossible to recognize errors. One might argue that according to POSIX *errno* should be left unchanged if an entry is not found. Experiments on various UNIX-like systems shows that lots of different values occur in this situation: 0, ENOENT, EBADF, ESRCH, EWOULDBLOCK, EPERM and probably others.

## See Also

**[endgrent](https://linux.die.net/man/3/endgrent)** (3), **[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3), **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[setgrent](https://linux.die.net/man/3/setgrent)** (3), **[group](https://linux.die.net/man/5/group)** (5)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ef3370af53ea95431355aacbf72174fe&acid=35131&data=ig-Sd1RvoS0wWB_CIN-UyDDI0LaGo5uz6Js0huPUoyrCie1sZhXjBrnUfx1-RyDEzxTuxusKAdLCc2ezrPEiN3ZIJBBMmlOd9x00oGfvNWzXvHR6hopQPpXZmGVxTuMm9scx26UXddfxwkhG8QyyzAwn4Ldfg0UkB29LIFUGFQoSACzvm0miPwcfHtJM3xUCGDjrp2BJdMdCFadQVUvzQMQrojdMazcc82XeUNKHhUhF0VZjz6pUdoLWMN3YDsFNc2tBKdoliSqdMzAZiJrqHP1_ZVjY24MmsbIcj1DKDOx8KYs-MC1AKqwofFodIqH66voem9D7jltxjTkPzt53tb7y4nto0U8xIc6WEubySRf5KAyhYWzd4DuB8NJGtFBn2pkn-VQvw9npxXeClGGkuTXeI5kbn7rL-001WfeiUiYVBJMEkPCRREAcj6dQUAf-eHo9pPxWDQVh9KXnfauzudZHK7xjOLSppWJaFQW_5n2DhMol6EZgXM-PkH_kXYaZ0a5SVMX5xG6eZPThDp_ilYnLdrA__I-naXgK6h8h0s5SqSSux3KvHcLzFeTdKId9jT9RzMYlGVmwzGaqLtOqWAQlvN6R_UhE4IqlxG95SpgTAj2mR-P-yFlMF7n-MWGFp09HgiFI4OWjlFck7uqsrTYDPNLlgFj9HrVOoLsxhHxEgJc8XqSUuo59m-eqLC3S2kwiHxrp9GtRMwKJt_ryyxFTIJFJjArw-cirIvR7slSctCAoyIuAW6Z4RQnTftJliSuAhfgC-MJOdUpXC4KeMOopp9st9dZul_HtnNLna8M3Z9lOSA8czkIgic2yBLeeBghxrZQpszTlKLK6I7shS398rkemn_Qa3_rZ6Xf2yfzwbXpzF25IASGqKf1ktcDpVR_cqfl9I9FqKxAg686NwKv2L-mH7I40o8SBMiIsgqXozrJJNK_qbeVPvyBBEvumiNzW4r_bA0JiW8kixOo5EZpe7qLgQ39lPgMAGDCoNPOK3gd51X-TmrGuqTzJnL1deh9-QEwtLFjPXB6a2dehNFdCyyfeh9Rgyom2ZEU87aJwpScM_HaiJrL9hSvzqhko04NcelQ8OwDQ7RlW-gY03TPlwunY6ilNKnkfru9I-90FZGzXKhK-9XoQNAgLXyMgMp-fH25wp-aCU83dI4ydJPN2QpBQOGGSjfj2P7RAaY3eXMgcTvnnLv3ZreAL9MX8YBzCjGRhHP9xeib3zaNSqv0FAD3avdFRZaDNddk18SyIGoFj7XZRFhcAhrD2kqYnlFQkRSMxswGHb_LrTNQbbv9KONynE4mQ_ZvExe-aq_zbSo33UDgOyvZjzYySDNzz8doMumS9mq3nUIlspAFtqDK3wS8AOM3HFzHE7ldE53Lxi1hxrIjzOEdq8_iB5BxtuNxv_TB17LDtNYnv6mWC90akYx8HFLJruJiFb9c3xJQEEnERa6jiMnLhlVrnpaBLtwC14-M1cbgKLRAXSGvD3dh_gssgrMSnOcSwNM35dWF3ppMY2jCTx-V-7W3p3Tes-VRca2__RJD6TFhhn-wBue-fMmPo6rsAyJ3sQ-wj1l2P8l1wV3Sv_39BT3SSnaL0Gq4_5ykevT-V1e3086I71ovGCcIyRJKJqBttuzFRRURtNFrLGKrbM_B9ktpztaOgZEFIg2tsf4g0oRSJ2NvP667YgkLGjTC3-oQde32rm17gpmLByxzxQJOuelNowqBiy4X8zGX2aX4EsR_b8KfDAHsmjsOiqtRhjnDQKjOm8EVfBSxh7KijjLp7FkYccZQr0xVRz4LLYo11A_Nu7yoImdJBemyiZhjn5KcJ13sVdUQ7l6AUJ1iSyuLodAsus9wcHCFuwoymc6OMc1aMTGNOaHtUonFs8yWPEhHGuwRXbFLYitklVhSGke9xunuZ27HWYJMLlrpQH2SmdZ38OND-VwmY0tsa6ZRz6eyr7jYev1WevJ7rnFtHtTigffmMS7gH-G6o6fza0UIyxv-qAtiH5oM5iAM7t3r8qS3eWYivUrNYXecPJG46Nslt6PILpLix4y5ryjgcL07rN-5L5RXQJ328s8nmgOfy7mhnUVM5st0RC_WkKc5sXmj6MXYOI6zv41ww8yLe4A4PXWaZ_tS30PhnY8rfGR6_QPxLTNE84H9LTmA5yVuEqR_SjCpcLyK8guMLbadGkjZgOeq4e3MT7YApk4CKKZzi5bqlSsOcTPlC4aZzzirzzHllDCIMqK4Yj3Znvt_eJh2UP7uOrXhD5A&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.028378&tid=102&gprice=D30XGzuhRDFpq8bZ4c49irRNrarNAIghMCydgVX0ppo&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCqoY4CXwCap7GHNa0odAPkN27yQeltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTOAU_Qd8Kjw2ephf9HL5Z6iAbhQZtqNm7tLicAppWle0eg8NysQE8j0tbpfnd5J2j09rY63yQYCFBFvFpUvt9FGUt6Sw0C6AoKD_g_TloDCvG2SjNeStUR9OSC2D3O2s7D163leucSxwMkPzDcxJcv4c9mrwwcFKw500zSKBgYMLDaYzdfN2X3Ccu_9i-vzXle9qE7HCQkBxtnh51tEpGTXj1eXjw5Mdb9uJq4jzR3I38GCQM9bVOFfeqJGGKLuxHHqX_P82KLnz6imAXk5sWfgAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYqNWdycaylAP6CwIIAYAMAaoNAlVT6g0TCPLzncnGspQDFVZaCAQdkO4ueYgOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJOIlBYAXg1UASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_2fpPNEJh2LK9jMF7M3abkmwl3zPQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ef3370af53ea95431355aacbf72174fe&acid=35131&data=mtV_-bdGVF4MIbFbmAmRvucnVWTJbD1flJ5-Gjk47LDXpOV5_WZT7siM9DYebHY9nGOjjm3DjNLKuAOXaTSB1Nh_C_PVDVdHIEzLCFPPDj3IP3g9Swhj3--gTBuR4f9yXI6RpO-N1tCqhVK-gLZTMlpyshqUcklj5dBBj1dA7s5t9PUI6U3tGIUam-RumKA733rvPhwlaRMUCT2B5Dl7Y6V4KfMWh5tBOmCpdY7cRoH5QPuzUdWVE_cOGVjQJjhajQnPwVbHOsIhORF-DkJDIP4jkyr_U4W_PpliGRbBNXM2lu6xAR9nu2AGHqukQX6KtBrPxVxnMCvZ-rtvK-pMLD2yWDL1PBnbqscopWyA5qqoYytj_vHrUruAPsSQ2-ongSy4yJBI0drhSlpqb3gsjmDr8wGLZV_sA4KXgKJFoiBZfgbncjAKxy_osP0e-ntQK-gL9I2T7dMah6HENPA0EhB8tyEZrg3Doo6APLLzOaXX7vrRdMe4lnNlrRC0X-7u_d2mE5OSWZlwqWutQQ-n40IyUksZb5rE62NQ5F9uXCwlT15XKiF_RMeNq9nRDb3h1GYc-9Mj8nefkseYTXP8lMNttVTuygzepU8X54LCNPEFT9MJO_5xQE0xlrxvQerGi1Gt-NG5zxt7-T-pGCJeHxsgn4nnGyr5xPYM_UiGZPSOgfi0vUNggGqWSit_-vCKQDp9zKwDTLHd6f0iAQ7neVGXDM87Pyyjsnmh7BwWziX-aaljZNYcJYvfuJ4aV3CPEwPauGwW6UNvQ45PbSpaD-G4fz2io8vwaF-EpWIHwNdIBIRuPWMWCdzeEEBnQQrBbutPRHwM7nwcIziH5V-G4CPbCSykUxmMq44kb7tSdTDMfo7isHmsIRu_8qhq_zb4BSfWOW3ADgRnArMSCDGQkqb-VxgcLht48YRCMNWYpG-sTMmxmBtUUXpcmWICfYPQPX2WF5QaGB2lUsDmzycwtbQrMuqEQKqYq3xWfhPr9Y9-zXMhKOQEee6KIZ9YCGdrHuGjV3peOE0LM1zSKhJ_4u9Mt9DsWayOsKxWwixMONxwAwKvevx5I8I_hr5GS-NK_oQUXs_-YFXRlpY1rf85fWBCODei1RbNRilJwhosv4nmLvJcgUaiPcck1bHpAwGdpuy10LjbRB9ozZHCS24EHw40sBAZdXokaDXtqr1PduKS4zzufnHrC_K4TIBwyBTaExxgrERMddTufuOUTAwnREfBsGnC-jtTB7r-He8WrkRMnmq98UTytesWmraN9JtdKi72YKyM8N47fZtJ_NQjzdbNWUBgc3pytIHVT0STK_tleY7qwDdSVkN3Rszus5Ulb0AT_WnKYoCljFmRnibr1MtidppPT_-fQISXD_pRAh-sgm0POHp2Epbwhoq9wtAZDa2ZpX9O3we8bUkfk2yHVYiooV9_uuW0h8bSdOjj0pjmWRgXiK2ZIrdOn5YGN5FZ0KPCjo0Y4Le5D1YApoTIV3iSmC9OCvZud3g_OulKMBzsGksdC7fnqhKCYgcZHSijEEqx-hNAsO2ah3sLK6NqLze1v-1hEBC4rVZl3TXQah2ZfP9hgGN1BUEFcC0JeaB1Eb8kvVS9jBuHfQo0XTf6rOI061ssniOPCltyjaQjtkqBDOmT17_9v7SnZLNc_20NxiuCdLs2ABDdp6KpxzEMLaeybqgFf-_m1zfDw2nHIn2mn7I7P4fUOW_zN1n_jCbR4LsQ6C6c1tOPeyLK4LAM7g&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.028378&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRYUgSjtESZhAnInSLP4Tl8WDBrBA_1q-6SDRpKAeH8cxb6dkgGTWiy9t0pR_I1Sl7vqU-Y4BuGIpZeHTfjequvoppTGQ)