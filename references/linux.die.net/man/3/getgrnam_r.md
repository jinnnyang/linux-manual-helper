---
title: "getgrnam_r(3): group file entry - Linux man page"
source: "https://linux.die.net/man/3/getgrnam_r"
---

# getgrnam_r(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b4e20065b231cf52afdf560fb0eeba85&acid=30919&data=-Xzez8qkp26oQKJzr4LGlzC5K4JsW9UGYF5JauG4wrNMVdzo-8sbcgQLEE4Z7HmMbUwpmF1kFpWIAjPczC7aRWY8xTuaU1KJg-Np-NYOWAjc6QozA_WioBDbsxDQaILWhzqxERnKxo5j_ju78BXdHq_ZNmNZuBnqVh1Ws9hIXX-q2alx1gAHnata2As_gCw95DAcJntnp__0ZnjYL8yCz2F17pzWseApc6cIOHFv25LnpQgKMpPmGOJi6cizaz3_CjuuZT0VkVs4udoAi9rvVjwyRY8zoJ2K4pWNU7ID9o_zp4Bg65mvjfj2bfbBiOFdmtE4HOK6NTdT3iXN1Ev_8oMhkefN53id4U1fqG0cuGj-k024rOaeGjYp6IrI2i37nIQBNzQ6U7K5I5t63ASEQMblIH8d26gXWpEnIQFvRfrOqY6A3X8ZzA6jaGhey_VMdFZ-Qk-GeiGvbXN2Odcl6LgY4GhfDaA5js9MwSQ709XVN-aARisdH_Hcmm7zc1xGigS6Alp6Byf7pF8PW84L-2DMNxwalv21Z9WfzwWeSUd8AdG7P0Yvx-oHLArRzGSqD2wihnHmYJUA0G4rAIXrqpV2ykwFPj7lcDNHmltCFTDL93SN-S-lNl3sH5g60ARwVG2TdzjzsPo1Wj950If4-lj4MT9Ugn6uTL__26lqUg4MSv3dD7Jg4cPZGQ3ND0-ZYh81NBrR7cq29gvXOAQn295tydX7zg-HYxfcVsF8O3dIjur20BRgAawx5XmARrZZKM_ETFehQnjoh_LVl1vwMafeGQIr-q1d77pplYVNh2P9fGw-d2IGo_JA3Rl1yu5Wvzmk7duyPefBxcYXDQtU3SB3F2IynErvNK6EO7K7bq-56E5OnXUGXK67Rp3wMpG8y3ekVQLmtRYayruYb6R-aGKJ-fiFEIQ__7GrDVKOzHD80axZ9fWR-UkkTt-7LN6Ht0qxXZ8cVH5IkOS2h3PcIhtSFr9jcpVf_HEO4YhRVtEp1m9alW0DjS3JmEtQMGOg4FJQsX1zKBPPLXUBbOBH-LwismMz9zQXyKgfU2EkoVPQVZorvryInGdiUKhwgQ3C3zCURYAFcN6LTo3_8XFbVyoC1-brklDMt83ZRwBjfYEi6ceN3gXVbTSo-LgcNd3SKdtrbKuEVPqutPvmMuNQ0QsFQ6Xjjgh9Jsw_ZGJ23nr7OtjLZlbvMDubGq8vGoqMQFR28PSF-DOczia5p5HV6kDIjAV9h1OADjR82cdmCcf4ddcVgQt5mcBBEo_U7Ian_1V4y-mNRKTdAPxGGligPbWUBta86mx4wBN3eOHqFozuUkRll3EPFUHPd1375sp7J34agS5Beph8un7BeoRZ5kckbaok4hKD4U101OJDJANSKm-EdXBtUgFoJglbzz8UF-HP2ZBwWXQ-634gFzsqjkiQ04C1NjAVY4W5QluIbPO81i_4CmREbR7Ngu6hgSv4lDX-mQfITE7bfLbzfOfc0wCv6h5j_2yBSUrWgY0Qy8DHtVfFtJgQyUMZMrmt0KO77yClFQPvSqQ16qprY9Xpb9l3DSeZD6TKt5GPUppvpoU-b4dnMwi4azOQqnhnU2k3Mc31QorySPtXbFCp7GYYyN_g6gz6X-4fAyHxQbCMg7lv2t8o4FBln69K_bgDaBe_NlV5ZHQgidnXzUbF8yh1d4OjvG2coOTAFuDoyJKEqd0dFefOcBP7ZqxdUPINrehgs9oljQOWQDtvW5ZixXgqg2opuJ4g34FUm7lSHw-7AwHlIiZ4lfWwl1fCTB6gBlzFBo1298BtnMl2yT7V8POwijO442UV0zQbshgtBdoZNv0U1HXu-I9Kw8L_v4JARFMaCrnvHvnajK1zz2htQ597G9v8Weqn8iI0C3q_kZ5tGY6nghbWPHM0mMawl1oK1VbVKWAHs3bs14hJqm4UpkjLzmdeqTy4WBqfkdcpjtxC3lVhtDlQMMbuKLa7Jjv3h0QvjPAfPUETrHeYlIqZTdwWIx4A-Zr65H1fepDExn0nQwFHI3VhnUiwXdshSiLBN2vgPyNQJr1-tcD-DACcRP7bQnIfdMDjB-AYW6uVodmF23ACr0PyVn3AJIlTA1Kyb-HcOTWUWYYTq5AQEw_V8M5zrcCOzSEmhbUz7ceq88ohndPlmpZIhngmIKCh62TYdOGd1tdHYN_wOs4L-G9A-j7gN-e8W3Lzk3SjWZ9-QG9eAkIWgfpUdXGLSX0ZugWLP9EUcfmc6elXCqmkZqnfx0GubA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.018489&tid=82&gprice=ZFziCsp4T_5xLNGKblhMc59yaxH3iOIitpzsRYLl02I&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC3IhtDnwCarTzD_CdkPIP1O-j6AaltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTOAU_QyM1QNsyuGJJSFW95C5wV0ZVxsu3OpPHgPcW2XsWrZpwsHGrrMa11uLJbDgFAJXxuEEdncMOF9YAJpZHSPy3mA0kQK8OcsWDD-l4C2oIWjnTWHmbRYrCODu9wfVvRU9Dyk79MmnFPnbvBou-lKueWmhWfDMkIVqV-9nA8MO-_U0o7GWc-kTzm5EHYuYA53EmNaQ8--FM4xup_xov9PfPAIOB5XBQbPGJMU5zKyf-p46kBdS1KRt1UdResLOVuDYU9h34Z1aYVpVABE6GHgAac6Z_i3MeigzSgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljOk8LLxrKUA_oLAggBgAwBqg0CVVPqDRMIlrjCy8aylAMV8A5ECB3U9whtiA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwn_1HjpBiDMQBIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_3CoLgH8vyl_u4y7zEN0UlhNBU5ow%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b4e20065b231cf52afdf560fb0eeba85&acid=30919&data=BKm3lRefIaa2JV37ozpAJXhEDn3q-6rwHVTlhQw-0IJRLbqxDFlUue52GywwBwhKtua63CEIksLN928Qs-NvBcx2dS0GjCIswngAb0cjXke8RPdJBLjtHoev34dFa8YsjeEL5g1HLtzyY-EvfoEYsbcWwx5bDNns4JhE-ZeCWy6TryjHaJd_8iivKM9X2N8mrjHK--d2OYioV89RDfwFpCt8FJJt1G_5lTJtJFADPu3jfG7UCtWPZYVGVQ-Nb5T_Jx2ZqrhRgfos79LBs2hqtaFZuioQ-XQrBiyfaJDPWN2jdhBdiRaIZw46mq5-86p3_JxXpIQZS7lVaxQ_XdpqzofvVb53dpgqg-5MkTfghOU6GIQDMwTTiXKFfBzCS8Yftm9NP48E-b5YaEdgnqGE-bCp3TLOoTfpqHe0OFr9s1vz6L-xQXDqLrk_UxRcvPMQuflcuYcfXiQkxoHZVSzIZLVy_JGL4piPXsuuG4Y-b8knJzGpZ4tMboo0YY3AZUGF34vck2jndpK5QxObDdcNNnp_YakNbaWKc_gVydfe8EAU4VW4wOgX87CfVMgwsw33wxWOqCCd_h0cFfXhIiqg0e8zMr4ONFicOUBwT202UkPSepYQfjwD2vwYIJBdKEIVJjUR1CWD5NPOE6T65LNIJt5kxmqzDZEhILqmivtXdbByv5kpXfJ862GvmTIeMjkC1MIgj6-M2y3_MbwCkMLQ9vmja322N1D26TUyZDbynNQJX0B8LgwNXrIUEqayJlsN-0JIt9TgmwD1c7uahZq__xOcJ41wdlaQVwdxbXYwjOjbBV6-SZzWMPIMHoGBWKjdTP47NnYNLmHfcKAlQoMLqn-HlT4rwul_3kTDMXZRHaVMuiSQELtukd3NoCNMEQ4kIMPCkC6G8xsvWv5vNRuvGocYInLCWxjad9zPa8304pWO2b6IT7gAYyf0pkPwl43VHZCCKgGrEWIFIBrfrBpFVF-mvmnvSRmZzoPJl9pZnfCAbAKxAtw2ZESk8yt46bJdxFFlphGOxIHtRbwkm37YyD2emgJ4rocr7vq958GnwySnfQo3DGLnGWWSxx4I1X36n_zlAEY9tbFaaEFBn4NjpQcf1yX-mPJ5gqAKS0j3-Cx5U31XE-zCb-9TNjrw7PRcNMnpwzRxioVdpg-00ph3kAsW9ddDoXS9Fh-18oOGX86lqgcaMl84ivr_eJoyhIMaHzeSqN_No1Tcxozvs1Hyc0dYtYezrL5mrSH32sawgDKIhJhleNtmO7UDHUicrof1y3kha_Uwh-4CxrzF93jFjsnTQ9UpDdBk6B1G3omDcOEgVz_eBStBYrrpUD2MidH3br3BhYYwhRjs2rBE-4jNd8kef4ub3Z7_8g_UuQvWp9d_8NJ4adtLFubohZOG5kNkZLoY_sVMc0LWkD-un4nSHeeGDQhhg746-MZ2tUdpAjz2R4O2k2A5FuAH9AecJjI-NDJGaupWnKkGpDFPkZicdQiiERRGRciKh-q1OBurewd2wuuWhpuEEAC__OzldswADZ4knPLeK2OyrcMJglRlB5uVvVUqrdV84-D3C0hHHB3IbVgYxHjdIDn50nGtH3oJ8AZwCiWKzsAmInzQ-a4C6XzZuDwqZdjwQqcF2zUflMBfOQGo1WG6I1F2qkFdJWMCNyQZuwTJ5QYscFJJ3LqEK-buPhE_Md_HJszdtfb1Aqy4uU5HI4CiLfl-83AL-K67cU4IzDt0rwnv4OkctTsaXA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.018489&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaThFAN6AuqfYA4G3ZVK7XFuuxJe49AK-xgbDz9mNRqQEnryfoLAJPw7lUyDn_2vFjxOP3hu7QK2De3CGUekDIBr8t6DJQ)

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

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=97aef2049a0184afe43122d035d290b8&acid=35131&data=J9rm8LUoPrzUPR5tN2jkignBGzvJSX8c6bBamrNEcxFDRhu8onhCz4WIs9fgWFE1FtZSMj22WEbumuNINQSIYcz_NWkUQB6WTQEh7fmL9VsMxpJd2kyxJoOVQ6gkNJ_zyXiGpham1E6kutelT6QH2a1UuMnP6_ofXOjQEmDUnciFVfUWEGYOW5eZRYlWaUXabNVaUZOMDDCitpQTnk9iYImesCYOtZ4hsH2zSp1Qvb48xbw-8yxSzlp7K2Y3jPzQubJTmjOwIRQBfpdgecz_iV7NjnRyM5jP2OfcVNs61nuGnImwmJg_WtLBmButEcm53kNn6qwWvRosFKEbSW8zDCy9aVHWzzcbqPtRixNxdZAVaQhk62yvwttnuICEnHzUbESdunfBufvKKFhHgpHFAfD_POGVrzCxeoeL4owd7wbIlDQRfUBaBhCmq0wGQ38jtmfAnRPfbQwrf-YN1qxDtW9njzq3XExBmljGPDNe_6oW8TeEtuPjRF1uWrQGBN9iwwgriufZwlgfmpX42UijkK63g5nI7RYfatvNrNS3aeE6PTW7S-7GDAN-uQtQeWwdKmL2cAyORnX_AaFHNDdXfk1St9PMf3qdNdNckah2PwTAoUa03-wobKfcajqAvOxWgyXLqQZeOIDQDWcxBIPAH3IziGmzuVByr_vFoAkkYtJRqQHbY30IBqJ6o7z8kfCoatJh1z0AgOjilpG6MhSNkN35XvN7ifBQKTb8InJ5-LVbdU9-g71GZQGPk6mKiTXSFExkogyPMHyOonF8rV3hIEnjpjgRJ7qJIxRFvSH5inbj65Ahpiyxw4Mj4rcD5hkJ5fyn2GbIDolAZ2G-x5AxA8TbBhZ8Z4Q3eQYxnYHB6WXxxCJ2Wmu9oo-WqcoiKXhetvnIq13AolCJCnTfXSeroT_10s3gQ0u5RqI3XfEC5RcRABWkx6XsiOIN4xcLeSFTi3azvgQj5IpP4AQgN8IPnI-xrJHZqWFggToGr_Tqj66Vh_RtAsqWkX9IN7HFyOVy04k-gIkaDTjjdyr94XjZQFVYNqf9_7i9-WCNZkIbW5JNWuYHIYVakVLyX5lyo20h45nzueacmeZVx_gw3v9CY16ed2aMf_8T_vKvj0Rwvmhzyd44xy_1_zrQjPFB3so7XUt9iUie2G1nHLTZVYECIhsl9SnZkmaX1MIwl_dNxbWh85d5LK3nH-hXX0L3rCgb1JjJcswNwOG6OVLGSj6M_efj-GTk_Y-LU_1QgUbZBVb4_iPh4wTa4uBpVxkSdTeJxBQPsj7V244Cjh5h4lWYBfWCn-V5GLkdENcf1UFlFgOTxiKr_0Gq-unrsM58dZMbPClRGDtBH3c2wMy-MYl1pMYruIJ1QOBWBXd00o8ZnyuqrWeMEivmPNhu4MqYUE1IxE1QE2_x57NNLm2p4CPg04HTAZW1xyWdSICBLFmn0ZaikRkZEBh-5F7QIq9uw01XlK9nZAV_xjEPU9wS3mR8f_SFGmmtNd__qNH7lBFqJlAf8iCq0jqx36lCTZ4ml_9FluawIcXZW6r2p7JgU_J6HfQqHNxjHJ7_ggAtgOR5WL57HjcqpevcvyNhYrBadC0NSdIQKFWUBCvZxJghibCj24zCwpSD_1s-U_WXlre1eOdgjWoXGvtUmwkQIJE8b3lLK0e_N2XnZ9yyBna4jOJQO7gKVcesW95PK6_rbZWrrO7Vvg5B3YZHY3bOEgib8Uz5W5IDNPRUPqdg7eEMbWbVLyoyvrGck8TzoH0o8Qrx6kejI0_DWjpKbGwRx4LNePsljs3hyVYcxl5fMIgjsSD19gRMVRmoHuMWuLRS-GsO0ngc7UdMnoxytbqkD12WozBSayje5jgVkNlsOGzJKsTAZYweHB05_KQj3d1RIuY8mG8D5KH_xHh7N4BxkYRRQVYeXE_dCHUqwEs5o4TbEYEAY_eE2P-FN-18lUUikeXacGDIBlFDGzfWw_xz14Q5-7cKq_qk9R6mIQsv6Cw_2UQz3CaNYCYxR-ifRYRvWp8boGB4yKmd6uqi0LcO6DrL3WHLAaHNQGdIu9dv3Esdq-Bx6CUybae74MjKg4lFin-vqXdFfKwRGzteK6CyhItTdOqr7X486FcRaxcZ_GkVoB3ZtpW8PT0luWtFGnNEleM6XGLTv_km_620WLx4lXNWM_ODQ9WD3aeASAJm2PyzfbdfeRDdK5KQWiVtCtoAGQCtIIVQA5mSTj09hGlQVWf9YkxGGX2E7Fs6UBkqTXbwXjbLuw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.021062&tid=102&gprice=CvhQZISusWHmm9wyxRnozfES8T-uYpoj7ARYFOlht5Y&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCeCsyDnwCatz0D_D2kPIP-di7sQOltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTOAU_Qh42f89VJLtHMVg8v-lrzgSh6grTwwimVORuWCIkNVVBt8dtnBs0scd-nGapkLVxjqphIEAWo_GjBpdpUznkn-Y_KP58eIiWC34Hd_og0qvffqX_jgTSs_mZAYw6_cUfT2VA4N3adJb3PUX8ZYTMjQ2e21NeyJ4DDTWYa6b72Bg9cunEiEGUUCZZRd1EPuzAyUvyLi04nb7fUD_sOGo9WAvaogJCLaCph7ir1W7FgK68PQFDnV5UhqC0nbXqIIC92WzAnYgo-L5935GL3gAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYtZnCy8aylAP6CwIIAYAMAaoNAlVT6g0TCKu4wsvGspQDFXA7RAgdeewuNogOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJ6iYxCARo0EASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_2eY0yNr-6aqmo80EzGi02Ml7K-qQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=97aef2049a0184afe43122d035d290b8&acid=35131&data=5c0ewLs1L8sFCk6X1-GrURbIepf1kQG6hNyk1oBjiWpApO-51eoNA6dJYGV6O6vPAno7bT5TOOrzE5PqXDpJv2h5OouzY-u3H5L8FilKDQOOYhE-EpjIKYPRVGQ_NK1mQAGBhBPi_867eOS4I8AmSSM9jVIKNAHV5wvh_xMhiFDvQuKNDEVUSAtUUzxMMj0XsiYBesczSG8C6__Cc8osoJvMn0xJ__wijIRvshY6tk861vDYZ7IlhA7RL6FjTMU2dR5pH7_PlZJ9-RM-q3_uKHHlRxYJPNydpHgN88L5M6MionUgB8VnMMP4omCQ8H4khZEJ8YBFbbTVBxRVBtq7JJ4SSDPB5KCAdSzZz5dGSngr1LRmjQrFUm11xzTM8hvXrXgg2kLFyPzlAmYJ3x6kynG1BvkUnDQaWL1SXXk4-9G2QEtQokXpZpVASLCO0tfw4lpYTNH7I-02jIEiWgh4_Mf31Eq1SG0j-7VxPCOqi4DMfQ7_NZXWN8Y-mzsgTDxKFCVApGA7UE-2fdh-FSvvJd0kXr3qHB6zNB8xmqxdowrufiN0UqIZmlx3MmvoEdUjf3ugE9b3SVhwaZBhMOmaPM-p4iAVZLgvN7grbDwnxQ_ijeVlcD6dUrwfQS4CQEDXhzs9gZ-SbFdJ98WyZQqKc8ZFnt0kZzRQiH1HkbaRp6HpXjezDyPYW2zG9PSP-gNu6vOjLfcODj93W_zDpw_wk8TnEKB_R4Uhi9l0t015UkbqiBLpKPnBSBcziW9GiMZNDSMoA_Q8XNgQtzSx0i3zLXh0dhfnF1Jf9ThcsZL5pZZE1XyVGWDjdEcYnXq5mmLrIrmjChfMoCNs7x5PNtqiUotU3K6WLcXupFIuX5xzvLUWsk0ygeYIAQtkPINDRovTKFR36uj9YW6fpMZzTNP1h4qlOq4chm7Q9im9JEqQ9Ravt5pIsLT0vFa0LF2oOi5VeVwHvECcHrF_RSQsFnoI8aoV-SqGv4PKtargatNPOVnU-WqlsxVSgCaO0a0CfYR3hqjXb6Y3qlccwQOpLKYOxQSx9ML7tM17hI_mRaQuEbyTGeEnSkApcr8kkjLQWjJCKnR3qIOoAN6nOvukSObQPDrEe8p_LYS-MTDJOWW582eHp99xYMduzK7c3i_4aTlEULjx7G6mZGPobtBmsBQ3DnRfr9FgQbxxRCPBnmeW0pmovsjxec42G7KNzYPcoJQrDcO02VKQMI4ahzbxb2-FNDzvav0oSyCuZypq50fSJW5qJujitBmVJ3a7QrK5BUyLlkqmldBJ-Lq30ilI8U8XcbU2oldYX-8q6PSBdI5SRJW8zWuDl6YpP-ZIS58O7jqP-0Dp5-lUHihazUMwRd0hS9f8PySw34vcD_dkVIn0zCz-glHej-Rubd7bNuxxTZI32CvYPICA6M3CPL4LIBqnb82Y3njaLpef4-BvVfZtuT-CIJlLT5PeRrrol7bSTEMkXUHpOmU54sYEPrFLu6b7lbkuggn4U61PKaxRnXMa2aUeUaDlYJdNPZGecXOxn2wLQHkPaK-8hnjco_C-xXAR_sCmc2SnKDQlkFBTqXqnIG0JAm3Q7iCAnVLbTvvbYWC9au-z8Nk1k-i4_onJbkCv8OcjmzliUgnIGHadWhGGhCPI5H9DRbyei2Msntm0wq1oJo_HFOEI9fwMB-G9UCA1jhGiNlHCN-4muowyBiz4_qb09QJzmfg-sX_u-hF_6-g_q9ySeVbyPUvyp-RGOoz8kQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.021062&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ9HBTb67-3oDs14cxGJDbcPtzWF2Kr0A0Opv7XSi_eNAxb_K_tWJkvuwcIVKrok2YFBjZMh1waOMlyDx1Oa7kkBG_oEQ)