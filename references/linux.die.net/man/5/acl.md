---
title: "acl(5): Access Control Lists - Linux man page"
source: "https://linux.die.net/man/5/acl"
---

# acl(5) - Linux man page

## Name

**acl** - Access Control Lists

## Description

This manual page describes POSIX Access Control Lists, which are used to define more fine-grained discretionary access rights for files and directories.

## Acl Types

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cr3m2hbkCap_2CrGkkPIPzfTNyAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2QFP0ILWMvwoMrs4c1AxVBTzJVJ65mSejvyT_d6TWdPMXCQRvrKIc0-V-GOpqNVrhezGKhp-4jVp2XMgAz7FCYnd8_bkWrUoFZT5GFCePPSUzNYHaES2ABaRM1PzxLledZL0pHoCPX7m2eMwUWlpw-4azKF6N9Ki-SGzTipcdXPOgGYBNC_1uRlEJXSuB53yR7k0cjdPkvE7l5FyyeI_uzcSpg8QD7F_Fmd13AbMXKH2RI2db4eXdZs9V7gfvYQrqI0GzWGq4NhgVUH_LTrY2fMuABnIcPzKSL5mwATB9KXH5QWIBbrMy-FYoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjabBmoGzlAOxCQsFICQVc6P_gAoBmAsByAsBgAwBogwIKgYKBJbisQKqDQJDTsgNAeoNEwjg0cGagbOUAxUxEkQIHU16E7nwDQKIDgm4E-QD2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI38zBmoGzlAMVMRJECB1NehO5EAEYASAAEgIR8PD_BwE&num=1&cid=CAQS0gEABaugfc3gbNCLxqOcsjdRhdwHx-Nv6O4g5bn6eCHLgbLlse4P_POVgpcJ4SA1l61K1_TaP3dnv7lqpAeZbI7Z4Rfelj4a0L5NcdgoG9uH3F41dQ4vLbmothd3LxRHalte8Fg7lty9lFGBE69zj-3TtQuKbeap5WeJn0rRmDDbQYTlI2oR5HUnXGv0vqdZ0joKXYEsZWZRm5JyZUCRtk8_XMqHcLQJmx5T_keIZDevpeh8Khj8s25MUSTs75KHQHem3v08P6dbbRADAiztUQggU9UYAQ&sig=AOD64_08KElU93qwWExussS9l54mf40mwg&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI38zBmoGzlAMVMRJECB1NehO5EAEYASAAEgIR8PD_BwE)[9.9元囤算力，Token一  
站式调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cr3m2hbkCap_2CrGkkPIPzfTNyAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2QFP0ILWMvwoMrs4c1AxVBTzJVJ65mSejvyT_d6TWdPMXCQRvrKIc0-V-GOpqNVrhezGKhp-4jVp2XMgAz7FCYnd8_bkWrUoFZT5GFCePPSUzNYHaES2ABaRM1PzxLledZL0pHoCPX7m2eMwUWlpw-4azKF6N9Ki-SGzTipcdXPOgGYBNC_1uRlEJXSuB53yR7k0cjdPkvE7l5FyyeI_uzcSpg8QD7F_Fmd13AbMXKH2RI2db4eXdZs9V7gfvYQrqI0GzWGq4NhgVUH_LTrY2fMuABnIcPzKSL5mwATB9KXH5QWIBbrMy-FYoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjabBmoGzlAOxCQsFICQVc6P_gAoBmAsByAsBgAwBogwIKgYKBJbisQKqDQJDTsgNAeoNEwjg0cGagbOUAxUxEkQIHU16E7nwDQKIDgm4E-QD2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI38zBmoGzlAMVMRJECB1NehO5EAEYASAAEgIR8PD_BwE&num=1&cid=CAQS0gEABaugfc3gbNCLxqOcsjdRhdwHx-Nv6O4g5bn6eCHLgbLlse4P_POVgpcJ4SA1l61K1_TaP3dnv7lqpAeZbI7Z4Rfelj4a0L5NcdgoG9uH3F41dQ4vLbmothd3LxRHalte8Fg7lty9lFGBE69zj-3TtQuKbeap5WeJn0rRmDDbQYTlI2oR5HUnXGv0vqdZ0joKXYEsZWZRm5JyZUCRtk8_XMqHcLQJmx5T_keIZDevpeh8Khj8s25MUSTs75KHQHem3v08P6dbbRADAiztUQggU9UYAQ&sig=AOD64_08KElU93qwWExussS9l54mf40mwg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI38zBmoGzlAMVMRJECB1NehO5EAEYASAAEgIR8PD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cr3m2hbkCap_2CrGkkPIPzfTNyAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2QFP0ILWMvwoMrs4c1AxVBTzJVJ65mSejvyT_d6TWdPMXCQRvrKIc0-V-GOpqNVrhezGKhp-4jVp2XMgAz7FCYnd8_bkWrUoFZT5GFCePPSUzNYHaES2ABaRM1PzxLledZL0pHoCPX7m2eMwUWlpw-4azKF6N9Ki-SGzTipcdXPOgGYBNC_1uRlEJXSuB53yR7k0cjdPkvE7l5FyyeI_uzcSpg8QD7F_Fmd13AbMXKH2RI2db4eXdZs9V7gfvYQrqI0GzWGq4NhgVUH_LTrY2fMuABnIcPzKSL5mwATB9KXH5QWIBbrMy-FYoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjabBmoGzlAOxCQsFICQVc6P_gAoBmAsByAsBgAwBogwIKgYKBJbisQKqDQJDTsgNAeoNEwjg0cGagbOUAxUxEkQIHU16E7nwDQKIDgm4E-QD2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI38zBmoGzlAMVMRJECB1NehO5EAEYASAAEgIR8PD_BwE&num=1&cid=CAQS0gEABaugfc3gbNCLxqOcsjdRhdwHx-Nv6O4g5bn6eCHLgbLlse4P_POVgpcJ4SA1l61K1_TaP3dnv7lqpAeZbI7Z4Rfelj4a0L5NcdgoG9uH3F41dQ4vLbmothd3LxRHalte8Fg7lty9lFGBE69zj-3TtQuKbeap5WeJn0rRmDDbQYTlI2oR5HUnXGv0vqdZ0joKXYEsZWZRm5JyZUCRtk8_XMqHcLQJmx5T_keIZDevpeh8Khj8s25MUSTs75KHQHem3v08P6dbbRADAiztUQggU9UYAQ&sig=AOD64_08KElU93qwWExussS9l54mf40mwg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI38zBmoGzlAMVMRJECB1NehO5EAEYASAAEgIR8PD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cr3m2hbkCap_2CrGkkPIPzfTNyAuf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE2QFP0ILWMvwoMrs4c1AxVBTzJVJ65mSejvyT_d6TWdPMXCQRvrKIc0-V-GOpqNVrhezGKhp-4jVp2XMgAz7FCYnd8_bkWrUoFZT5GFCePPSUzNYHaES2ABaRM1PzxLledZL0pHoCPX7m2eMwUWlpw-4azKF6N9Ki-SGzTipcdXPOgGYBNC_1uRlEJXSuB53yR7k0cjdPkvE7l5FyyeI_uzcSpg8QD7F_Fmd13AbMXKH2RI2db4eXdZs9V7gfvYQrqI0GzWGq4NhgVUH_LTrY2fMuABnIcPzKSL5mwATB9KXH5QWIBbrMy-FYoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjabBmoGzlAOxCQsFICQVc6P_gAoBmAsByAsBgAwBogwIKgYKBJbisQKqDQJDTsgNAeoNEwjg0cGagbOUAxUxEkQIHU16E7nwDQKIDgm4E-QD2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI38zBmoGzlAMVMRJECB1NehO5EAEYASAAEgIR8PD_BwE&num=1&cid=CAQS0gEABaugfc3gbNCLxqOcsjdRhdwHx-Nv6O4g5bn6eCHLgbLlse4P_POVgpcJ4SA1l61K1_TaP3dnv7lqpAeZbI7Z4Rfelj4a0L5NcdgoG9uH3F41dQ4vLbmothd3LxRHalte8Fg7lty9lFGBE69zj-3TtQuKbeap5WeJn0rRmDDbQYTlI2oR5HUnXGv0vqdZ0joKXYEsZWZRm5JyZUCRtk8_XMqHcLQJmx5T_keIZDevpeh8Khj8s25MUSTs75KHQHem3v08P6dbbRADAiztUQggU9UYAQ&sig=AOD64_08KElU93qwWExussS9l54mf40mwg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI38zBmoGzlAMVMRJECB1NehO5EAEYASAAEgIR8PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVGl4Hwl5qnIODEXBWAJjObfJ1nGXv7eH766rLbUAtdiEBlxgG-inrfHUR61bEF8WHHNXa_yxiaw3AQukhdkQiBmFU8xORb0gh1dGafYI8lotp0eIp_-o4fPKbNRYIr089MSUpfoHg1qxXrovYu4yLethfu9fQC__40RTlNGz-KL-BcRAzW47DW1nZXF5A4dIoR4UFEppcmtCkPAjJ3MlojvDQxJKfF28SrEDHejtOyNs1OBxwF-PxB1GHOSdg-KnUb4IEheK8ezjs7eOoheSLRzccRE-HhTsjR0mUX5bT0vnMeARK1u34_4YxH7Op4xjmrZDN0HJUDOT05Tv2uN08Odo6x5xgdSy9-Ma_J6g3aBd8Rji43cg1NjgCEwkhGSyTOWoGvfG4SbGsiFqnL4kvFego-5Uu2EuI2lo8f9dzk9L1XvV_hb65RSYb5DQIca7CCxWv745aFdShQVNPStjtux94_wThklmUHY6u0OxR5eC9ExtYU232AN4ZVpgRrhbbOkbB9dC3ElAQs2zHy2mrt216zejY62v5QSFCu_avbDRUgOLAiq9b5Ta5wir01QADTywulGvdrC8_4SEKR9oJDcsIfGRhG19pNjkHgPe18gx2BN3lbSCv5NQZXnGohZ_J5aj3zPsrxaTpEb5Zv9yc3izU3Q6qk67rOM3qWMnErUx2DiGqWUAvCjgk3M3tUJ2CavX1Wxg_NShbrSurcNSg487phWIx-GoOpYxOOnqHpGGjBpcot7mWIiXLyXVc6kSi8yPpgsNyNfNPIqCM1eCGYnutusUxyj1PANK6L9fEKKz1draU2OQweOCMs86nPfXkAs4o7rLGEEsbrABwvkj-J2nvl-4O2KeKoWsGt260Mrc2kxGF9SvE2tDQikhECiN3bnjlqqFrQmpwxS_iKSs5BLBJxZYSY8An5zy8gptlUHLrRa9WDqY_DWFiQyKp8d0HImsKzQUHDbuVsngCEHq6mBuVvSYIARoc_kMkSUMMTO6jWzroR4Vf0XqPrvTztM8ps1ilTqkkUvdjkkoUoLrE-JZgxr15XbFR0tcDwG83t4GChJLQIfJX27G68eN_TJEo_23zehCJoH_c7UMcomTuGQb5KVAGdVOuwNmiI-WMCVlcwTxNrajXwyM8DdiF_71QAY87q1DSmHuO3hqi_omZDKE38FYhzAhxScxyen8cONEMvDutFBJrlzmQqHogpiEi3LSWdAlj2vxdeWyqc4QrrAvXxaUOvDGe92YjS8U19x6vh67GXZjslmYXqXXXvRUueA6eRP6t-WpJK5R937hYQ1or4S58vhu3H3rHEAOs-Qbrkc5bKQ-tZJ5MfwBqarxzUbWCPh4RZ5BOgxKpTT5lRdZ3GE3iE9C7RixyVnrLxCBuvWG_FaaWEh2vQ7YyjqXFbnrbQD9thS7j5UUt_9I89ZJYJ6m9D3AVuusUvbmeX9hmVSMBVdPvIfGPrY0fN3PnBI1Qhq-otIMtRwdCva1KMRa9MyC_l5C_nKiHfhMhLmo6xF2f81si54t_MgHySpVucjsA-PeKusfT0Ta0ACyoSPWkpq2324LGcXQmYyPEZ19k711KTT-A2v_nwHFJDjDmTZaPfaMGTVBZDW80KJTvMXPhAVlhgEbCw3bO4_u9XBtXn597Ft9bJ1gcK5dXB8-nAG3h1prGv64Boj2z6VbKQthohRtCGaOveyaA64Vrk5In3X8AKyDe9QHtF3crJrkPG-DYS3w_0LA5Dnirx-xB9Qg6Bjj3rjiQwOa01g4a9eku2zsXHOgWY3YrmqaWJbOrTKDkjRTjmt9nQzTst5neb35oyuCTkkdA-0-K7YA0UCaxvi8SM2Z9Mh5oTpAAWU4YMbivl7moXN3GwEc7qEaz39VLhYaxiYGNF0mGS8fDgzErpEG0Cx73m7JXzccBOB4IeACLF90mo_4uXQDBvD9JieJX4nLR4ntRSOQROUiztkI_YVp9ivNMu7xYD2q3w2CVk-ABsowIfio0z6pisZOW_fW3wxCMZPX_ntzdKKLgOywUFidn3_k2T1SZT65Rg9ZUJMpZco36s1Sdr6f-i_gf4dHHAW3TLElZxjgoyZKwsA4v7pf3Zh4KwV-eezrWI-6oOG86-G_iaM49gD89-yMzdpkXGxD3L-OT9fNeSbPesNlPZ_oS2XiMOZ4Wux7bFMs_9AfVYCXv3J8xWOg-3JRzl727-Fg1TJ6v78vD8TrZD5vLp5W5nV44F1xIAuJvqBBtr94VUPuwLq9oTq07qKT_NeJrusHU-THo9jbwy_RUVI8nnEdbLlZrhVk8OTJ81lW9HOPpW0LjR8ZQdYzKwvZZ0pYN2qBSTK2vwPWg2i8fsSvCiqgqC-G3gVC7lhpzdvrfXv7zerGkrmfCit9EHSU2b1l4ko4n0hoIxi4_N7c0ZXQ31q9bA_uRpSAh39JN6M9Tv&opi=122715837)

Every object can be thought of as having associated with it an ACL that governs the discretionary access to that object; this ACL is referred to as an access ACL. In addition, a directory may have an associated ACL that governs the initial access ACL for objects created within that directory; this ACL is referred to as a default ACL.

## Acl Entries

An ACL consists of a set of ACL entries. An ACL entry specifies the access permissions on the associated object for an individual user or a group of users as a combination of read, write and search/execute permissions.

An ACL entry contains an entry tag type, an optional entry tag qualifier, and a set of permissions. We use the term qualifier to denote the entry tag qualifier of an ACL entry.

The qualifier denotes the identifier of a user or a group, for entries with tag types of ACL_USER or ACL_GROUP, respectively. Entries with tag types other than ACL_USER or ACL_GROUP have no defined qualifiers.

The following entry tag types are defined:

```
ACL_USER_OBJ'                The ACL_USER_OBJ entry denotes accessrights for the file owner.
```

ACL_USER' ACL_USER entries denote access rights for users identified by the entry's qualifier.

ACL_GROUP_OBJ  
The ACL_GROUP_OBJ entry denotes access rights for the file group.

ACL_GROUP' ACL_GROUP entries denote access rights for groups identified by the entry's qualifier.

ACL_MASK' The ACL_MASK entry denotes the maximum access rights that can be granted by entries of type ACL_USER, ACL_GROUP_OBJ, or ACL_GROUP.

ACL_OTHER' The ACL_OTHER entry denotes access rights for processes that do not match any other entry in the ACL.

When an access check is performed, the ACL_USER_OBJ and ACL_USER entries are tested against the effective user ID. The effective group ID, as well as all supplementary group IDs are tested against the ACL_GROUP_OBJ and ACL_GROUP entries.

**VALID ACLs**

A valid ACL contains exactly one entry with each of the ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER tag types. Entries with ACL_USER and ACL_GROUP tag types may appear zero or more times in an ACL. An ACL that contains entries of ACL_USER or ACL_GROUP tag types must contain exactly one entry of the ACL_MASK tag type. If an ACL contains no entries of ACL_USER or ACL_GROUP tag types, the ACL_MASK entry is optional.

All user ID qualifiers must be unique among all entries of ACL_USER tag type, and all group IDs must be unique among all entries of ACL_GROUP tag type.

The **acl_get_file** () function returns an ACL with zero ACL entries as the default ACL of a directory, if the directory is not associated with a default ACL. The **acl_set_file** () function also accepts an ACL with zero ACL entries as a valid default ACL for directories, denoting that the directory shall not be associated with a default ACL. This is equivalent to using the **acl_delete_def_file** () function.

## Correspondence Between Acl Entries And File Permission Bits

The permissions defined by ACLs are a superset of the permissions specified by the file permission bits.

There is a correspondence between the file owner, group, and other permissions and specific ACL entries: the owner permissions correspond to the permissions of the ACL_USER_OBJ entry. If the ACL has an ACL_MASK entry, the group permissions correspond to the permissions of the ACL_MASK entry. Otherwise, if the ACL has no ACL_MASK entry, the group permissions correspond to the permissions of the ACL_GROUP_OBJ entry. The other permissions correspond to the permissions of the ACL_OTHER_OBJ entry.

The file owner, group, and other permissions always match the permissions of the corresponding ACL entry. Modification of the file permission bits results in the modification of the associated ACL entries, and modification of these ACL entries results in the modification of the file permission bits.

**OBJECT CREATION AND DEFAULT ACLs**

The access ACL of a file object is initialized when the object is created with any of the **creat** (), **mkdir** (), **mknod** (), **mkfifo** (), or **open** () functions. If a default ACL is associated with a directory, the *mode* parameter to the functions creating file objects and the default ACL of the directory are used to determine the ACL of the new object:

```
1. The new object inherits the default ACL of the containing directoryas its access ACL.
```

2. The access ACL entries corresponding to the file permission bits are modified so that they contain no permissions that are not contained in the permissions specified by the *mode* parameter.

If no default ACL is associated with a directory, the *mode* parameter to the functions creating file objects and the file creation mask (see **[umask](https://linux.die.net/man/2/umask)** (2)) are used to determine the ACL of the new object:

1. The new object is assigned an access ACL containing entries of tag types ACL_USER_OBJ, ACL_GROUP_OBJ, and ACL_OTHER. The permissions of these entries are set to the permissions specified by the file creation mask.

2. The access ACL entries corresponding to the file permission bits are modified so that they contain no permissions that are not contained in the permissions specified by the *mode* parameter.

## Access Check Algorithm

A process may request read, write, or execute/search access to a file object protected by an ACL. The access check algorithm determines whether access to the object will be granted.

```
1.  If  the effective user ID of the process matches the user ID of thefile object owner,  then
```

**if** the ACL_USER_OBJ entry contains the requested permissions, access is granted,

**else** access is denied.

```
2.  else if  the effective user ID of the process matches the qualifierof any entry of type ACL_USER,  then
```

**if** the matching ACL_USER entry and the ACL_MASK entry contain the requested permissions, access is granted,

**else** access is denied.

```
3.  else if  the effective group ID or any of the supplementary group IDsof the process match the file group or the qualifier of any entry oftype ACL_GROUP,  then
```

**if** the ACL contains an ACL_MASK entry, **then**
: 
  **if** the ACL_MASK entry and any of the matching ACL_GROUP_OBJ or ACL_GROUP entries contain the requested permissions, access is granted,
  
  **else** access is denied.
: **else** (note that there can be no ACL_GROUP entries without an ACL_MASK entry)
: 
  **if** the ACL_GROUP_OBJ entry contains the requested permissions, access is granted,
  
  **else** access is denied.

```
4.  else if  the ACL_OTHER entry contains the requested permissions,access is granted.
```

: 
  5. **else** access is denied.
  
  ## Acl Text Forms

A long and a short text form for representing ACLs is defined. In both forms, ACL entries are represented as three colon separated fields: an ACL entry tag type, an ACL entry qualifier, and the discretionary access permissions. The first field contains one of the following entry tag type keywords:

```
user'        A user ACL entry specifies the access granted toeither the file owner (entry tag type ACL_USER_OBJ) or aspecified user (entry tag type ACL_USER).
```

: 
  group  
  A group ACL entry specifies the access granted to either the file group (entry tag type ACL_GROUP_OBJ) or a specified group (entry tag type ACL_GROUP).
  
  mask' A mask ACL entry specifies the maximum access which can be granted by any ACL entry except the user entry for the file owner and the other entry (entry tag type ACL_MASK).
  
  other  
  An other ACL entry specifies the access granted to any process that does not match any user or group ACL entries (entry tag type ACL_OTHER).
  
  The second field contains the user or group identifier of the user or group associated with the ACL entry for entries of entry tag type ACL_USER or ACL_GROUP, and is empty for all other entries. A user identifier can be a user name or a user ID number in decimal form. A group identifier can be a group name or a group ID number in decimal form.
  
  The third field contains the discretionary access permissions. The read, write and search/execute permissions are represented by the r, w, and x characters, in this order. Each of these characters is replaced by the - character to denote that a permission is absent in the ACL entry. When converting from the text form to the internal representation, permissions that are absent need not be specified.
  
  White space is permitted at the beginning and end of each ACL entry, and immediately before and after a field separator (the colon character).
  
  ## Long Text Form
  
  The long text form contains one ACL entry per line. In addition, a number sign (#) may start a comment that extends until the end of the line. If an ACL_USER, ACL_GROUP_OBJ or ACL_GROUP ACL entry contains permissions that are not also contained in the ACL_MASK entry, the entry is followed by a number sign, the string "effective:", and the effective access permissions defined by that entry. This is an example of the long text form:
  
  user::rw-  
  user:lisa:rw- #effective:r--  
  group::r--  
  group:toolies:rw- #effective:r--  
  mask::r--  
  other::r--

## Short Text Form

: 
  The short text form is a sequence of ACL entries separated by commas, and is used for input. Comments are not supported. Entry tag type keywords may either appear in their full unabbreviated form, or in their single letter abbreviated form. The abbreviation for user is u, the abbreviation for group is g, the abbreviation for mask is m, and the abbreviation for other is o. The permissions may contain at most one each of the following characters in any order: r, w, x. These are examples of the short text form:
  
  ```
  u::rw-,u:lisa:rw-,g::r--,g:toolies:rw-,m::r--,o::r--
  g:toolies:rw,u:lisa:rw,u::wr,g::r,o::r,m::r
  ```

## Rationale

IEEE 1003.1e draft 17 defines Access Control Lists that include entries of tag type ACL_MASK, and defines a mapping between file permission bits that is not constant. The standard working group defined this relatively complex interface in order to ensure that applications that are compliant with IEEE 1003.1 ("POSIX.1") will still function as expected on systems with ACLs. The IEEE 1003.1e draft 17 contains the rationale for choosing this interface in section B.23.

## Changes To The File Utilities

On a system that supports ACLs, the file utilities **[ls](https://linux.die.net/man/1/ls)** (1), **[cp](https://linux.die.net/man/1/cp)** (1), and **[mv](https://linux.die.net/man/1/mv)** (1) change their behavior in the following way:

```
•  For files that have a default ACL or an access ACL that contains morethan the three required ACL entries, the  ls (1) utility in the longform produced by  ls -l  displays a plus sign (+) after the permissionstring.
```

**•** If the **-p** flag is specified, the **[cp](https://linux.die.net/man/1/cp)** (1) utility also preserves ACLs. If this is not possible, a warning is produced.

**•** The **[mv](https://linux.die.net/man/1/mv)** (1) utility always preserves ACLs. If this is not possible, a warning is produced.

The effect of the **[chmod](https://linux.die.net/man/1/chmod)** (1) utility, and of the **[chmod](https://linux.die.net/man/2/chmod)** (2) system call, on the access ACL is described in *CORRESPONDENCE BETWEEN ACL ENTRIES AND FILE PERMISSION BITS* .

## Standards

The IEEE 1003.1e draft 17 ("POSIX.1e") document describes several security extensions to the IEEE 1003.1 standard. While the work on 1003.1e has been abandoned, many UNIX style systems implement parts of POSIX.1e draft 17, or of earlier drafts.

Linux Access Control Lists implement the full set of functions and utilities defined for Access Control Lists in POSIX.1e, and several extensions. The implementation is fully compliant with POSIX.1e draft 17; extensions are marked as such. The Access Control List manipulation functions are defined in the ACL library (libacl, -lacl). The POSIX compliant interfaces are declared in the <sys/acl.h> header. Linux-specific extensions to these functions are declared in the <acl/libacl.h> header.

## See Also

**[chmod](https://linux.die.net/man/1/chmod)** (1), **[creat](https://linux.die.net/man/2/creat)** (2), **[getfacl](https://linux.die.net/man/1/getfacl)** (1), **[ls](https://linux.die.net/man/1/ls)** (1), **[mkdir](https://linux.die.net/man/2/mkdir)** (2), **mkfifo** (2), **[mknod](https://linux.die.net/man/2/mknod)** (2), **[open](https://linux.die.net/man/2/open)** (2), **[setfacl](https://linux.die.net/man/1/setfacl)** (1), **[stat](https://linux.die.net/man/2/stat)** (2), **[umask](https://linux.die.net/man/1/umask)** (1)

**POSIX 1003.1e DRAFT 17**

[http://www.guug.de/~winni/posix.1e/download.html](http://www.guug.de/~winni/posix.1e/download.html)

**POSIX 1003.1e FUNCTIONS BY CATEGORY**

```
ACL storage management
```

**[acl_dup](https://linux.die.net/man/3/acl_dup)** (3), **[acl_free](https://linux.die.net/man/3/acl_free)** (3), **[acl_init](https://linux.die.net/man/3/acl_init)** (3)

**ACL entry manipulation**  
**[acl_copy_entry](https://linux.die.net/man/3/acl_copy_entry)** (3), **[acl_create_entry](https://linux.die.net/man/3/acl_create_entry)** (3), **[acl_delete_entry](https://linux.die.net/man/3/acl_delete_entry)** (3), **[acl_get_entry](https://linux.die.net/man/3/acl_get_entry)** (3), **[acl_valid](https://linux.die.net/man/3/acl_valid)** (3)

**[acl_add_perm](https://linux.die.net/man/3/acl_add_perm)** (3), **[acl_calc_mask](https://linux.die.net/man/3/acl_calc_mask)** (3), **[acl_clear_perms](https://linux.die.net/man/3/acl_clear_perms)** (3), **[acl_delete_perm](https://linux.die.net/man/3/acl_delete_perm)** (3), **[acl_get_permset](https://linux.die.net/man/3/acl_get_permset)** (3), **[acl_set_permset](https://linux.die.net/man/3/acl_set_permset)** (3)

**[acl_get_qualifier](https://linux.die.net/man/3/acl_get_qualifier)** (3), **[acl_get_tag_type](https://linux.die.net/man/3/acl_get_tag_type)** (3), **[acl_set_qualifier](https://linux.die.net/man/3/acl_set_qualifier)** (3), **[acl_set_tag_type](https://linux.die.net/man/3/acl_set_tag_type)** (3)

**ACL manipulation on an object**  
**[acl_delete_def_file](https://linux.die.net/man/3/acl_delete_def_file)** (3), **[acl_get_fd](https://linux.die.net/man/3/acl_get_fd)** (3), **[acl_get_file](https://linux.die.net/man/3/acl_get_file)** (3), **[acl_set_fd](https://linux.die.net/man/3/acl_set_fd)** (3), **[acl_set_file](https://linux.die.net/man/3/acl_set_file)** (3)

**ACL format translation**  
**[acl_copy_entry](https://linux.die.net/man/3/acl_copy_entry)** (3), **[acl_copy_ext](https://linux.die.net/man/3/acl_copy_ext)** (3), **[acl_from_text](https://linux.die.net/man/3/acl_from_text)** (3), **[acl_to_text](https://linux.die.net/man/3/acl_to_text)** (3), **[acl_size](https://linux.die.net/man/3/acl_size)** (3)

**POSIX 1003.1e FUNCTIONS BY AVAILABILITY**  
The first group of functions is supported on most systems with POSIX-like access control lists, while the second group is supported on fewer systems. For applications that will be ported the second group is best avoided.

**[acl_delete_def_file](https://linux.die.net/man/3/acl_delete_def_file)** (3), **[acl_dup](https://linux.die.net/man/3/acl_dup)** (3), **[acl_free](https://linux.die.net/man/3/acl_free)** (3), **[acl_from_text](https://linux.die.net/man/3/acl_from_text)** (3), **[acl_get_fd](https://linux.die.net/man/3/acl_get_fd)** (3), **[acl_get_file](https://linux.die.net/man/3/acl_get_file)** (3), **[acl_init](https://linux.die.net/man/3/acl_init)** (3), **[acl_set_fd](https://linux.die.net/man/3/acl_set_fd)** (3), **[acl_set_file](https://linux.die.net/man/3/acl_set_file)** (3), **[acl_to_text](https://linux.die.net/man/3/acl_to_text)** (3), **[acl_valid](https://linux.die.net/man/3/acl_valid)** (3)

**[acl_add_perm](https://linux.die.net/man/3/acl_add_perm)** (3), **[acl_calc_mask](https://linux.die.net/man/3/acl_calc_mask)** (3), **[acl_clear_perms](https://linux.die.net/man/3/acl_clear_perms)** (3), **[acl_copy_entry](https://linux.die.net/man/3/acl_copy_entry)** (3), **[acl_copy_ext](https://linux.die.net/man/3/acl_copy_ext)** (3), **[acl_copy_int](https://linux.die.net/man/3/acl_copy_int)** (3), **[acl_create_entry](https://linux.die.net/man/3/acl_create_entry)** (3), **[acl_delete_entry](https://linux.die.net/man/3/acl_delete_entry)** (3), **[acl_delete_perm](https://linux.die.net/man/3/acl_delete_perm)** (3), **[acl_get_entry](https://linux.die.net/man/3/acl_get_entry)** (3), **[acl_get_permset](https://linux.die.net/man/3/acl_get_permset)** (3), **[acl_get_qualifier](https://linux.die.net/man/3/acl_get_qualifier)** (3), **[acl_get_tag_type](https://linux.die.net/man/3/acl_get_tag_type)** (3), **[acl_set_permset](https://linux.die.net/man/3/acl_set_permset)** (3), **[acl_set_qualifier](https://linux.die.net/man/3/acl_set_qualifier)** (3), **[acl_set_tag_type](https://linux.die.net/man/3/acl_set_tag_type)** (3), **[acl_size](https://linux.die.net/man/3/acl_size)** (3)

## Linux Extensions

These non-portable extensions are available on Linux systems.

**[acl_check](https://linux.die.net/man/3/acl_check)** (3), **[acl_cmp](https://linux.die.net/man/3/acl_cmp)** (3), **[acl_entries](https://linux.die.net/man/3/acl_entries)** (3), **[acl_equiv_mode](https://linux.die.net/man/3/acl_equiv_mode)** (3), **[acl_error](https://linux.die.net/man/3/acl_error)** (3), **[acl_extended_fd](https://linux.die.net/man/3/acl_extended_fd)** (3), **[acl_extended_file](https://linux.die.net/man/3/acl_extended_file)** (3), **[acl_extended_file_nofollow](https://linux.die.net/man/3/acl_extended_file_nofollow)** (3), **[acl_from_mode](https://linux.die.net/man/3/acl_from_mode)** (3), **[acl_get_perm](https://linux.die.net/man/3/acl_get_perm)** (3), **[acl_to_any_text](https://linux.die.net/man/3/acl_to_any_text)** (3)

## Author

Andreas Gruenbacher, <[a.gruenbacher@bestbits.at](mailto:a.gruenbacher@bestbits.at)>

Linux ACL March 23, 2002 Linux ACL

## Referenced By

**[chacl](https://linux.die.net/man/1/chacl)** (1), **[gfs2_mount](https://linux.die.net/man/8/gfs2_mount)** (8), **[gfs_mount](https://linux.die.net/man/8/gfs_mount)** (8), **[mount](https://linux.die.net/man/8/mount)** (8), **[mount.gfs2](https://linux.die.net/man/8/mount.gfs2)** (8)