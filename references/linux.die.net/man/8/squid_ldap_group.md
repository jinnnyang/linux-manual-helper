---
title: squid_ldap_group(8) - Linux man page
source: "https://linux.die.net/man/8/squid_ldap_group"
---

# squid_ldap_group(8) - Linux man page

## Name

squid_ldap_group - Squid LDAP external acl group helper

## Synopsis

squid_ldap_group -b "base DN" -f "LDAP search filter" [options] [ldap_server_name[:port]|URI]...

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-Cka1vNddl948r2spf8y7g0jr0D7RwmQgsT8YXTZ3LJuqh13CajrLmZllgS4e4z8_prA2nX650uenitd9AfomLjVMIX39OnqI2fSDxonFlMihzfatY)[![Advertisement](https://s0.2mdn.net/simgad/6492130996153379159)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvO1RghTobZn3FquSU1DEjXTfRzOJvlQgTLO_HSxSkv0KXbz-nbw7GI_wNSHPEIJEmXkf4xAhaQ4yA1_AyeEkSUwKqvoy-us8L31OtL3JUm8RtE2AeP690ceNWTh7fdne50KAG2W8zx4GPRIbW1T7S1IWGgN0lEwOnHShiXwzeF_x1ofccG51EPMPrTkGPwMTHT076OUe7Qqbo7REPUGDYY3CX8urLunsucT1HdITztQgQeh88C6H-hnRvgBN660YOOzEkTFbci-yMQUPNml6kOaJyqrWGNZ730FshwWsBIqOfBACYAONJmiFOd9EUI6_HJH5GZtFHYEi3ge9f5ms42UokarQPeKvHhodSVLiZmtcSyae6T_Q4so9QNOmTB7hhB6Qu1nQ_ugDlPDlRz5R9fpieeUdk16zGxlvxjGxctbEllqiFV9dCjqX7UWl_lcBAGAu3ZjLUTkmkKriLVB237wexG6aFelQk3-6S73L1eldXt2QAkwKJ-gK8OsZa1hXH8ySa4J3fxKFX03r7qm_kpMqrDS3s290b116j1Ru07dQEBAmbyCebEi4g-JgTK1DtlGYhO9a1g-jPN4tnzMw55gHWAAL0SRd3rNpudJpIQRIh07Z7O_77HlbxeeFJvJRtMy2KhGDnRLtyb3nBXWxGTXH87QCifOr8Qn6HJjrUeVqZsxd4zRJemuNpKYIYk5jB7YX_cGGJBJJJTyJeT-YMZ93LLXgsbV2u-OyA8sGkkpVCZMVGDhErPnUeDhuK3c3HvfbHVkMT2eq_ZQhLyUHPlpk_Myho22Zbn2zE0fHDwMkCBozpAdBEV-rGgkeVX8u_7xoV3tMuiNvQU75C-bDJQQjZQroo8iB9obzG7W-Q4YjL27I-DnjglXpjqOjt4eumeTjGOHBLmkamoOVTeT5pKPgGEwMnRWgaSaMG5DwISFg-fIuI2v2w5-Y7pQTiS7Hjx6Ke7W1fKFPZbtW10qKMzeU3fT3rwXKKFkjmmkABAZIYXfqtcdiKAIsfHJyeAOI2vkt1LBp-RE5y4_RycGbOendDXY4mJkCPRparBTOpEKnd4mze5b8akTmZLboraIZex_kgGaO1wYJ4ZI6TV3gp18qCJW3DtMz0_JjxGoxcRU43h_FZrrH4_QJc9sC5IsL15uaOHYDbqBRboqc2tzHS-X0Si7vexhZqP_kXgEIpz9EChQOWeef6SkbDcNc73ZeoslFabHG-WBhPbwPbOVkDa9rTxAvrDozEOTCs4wOpA-Ie60huWFI8yfDc7-RHcQ97DStUUSUn_cUgCryQ4zPnt_gorgAaz2TuJhdtqt5lWfWpCVPdgzVekMo0b1JPcT8Oc-YoaP-mZutEy9VkaLrHCf_VEdkT3UncmNXGcD9Yu-jqk8jspV5_ipWj4aJFZ9--02H6Xx3JwcFGwc6-0obKp78OkxynP4kZCk5joXmF8r6OMChgj0K1W9XqsN8ftEUd8BROKwvUpIsKZeJpkSuT0KTHbs5L62LaLwwxSAQZ6FO3EKhGHJ9WIfD9kL7ck_IW9u6cncQl0eMlipnEFvCj4G8M0p7QXAcg2FG7MP2TAkpzvLn0tobWSDotW0PEeB1J-Zgy06HphXooi6EBpQ_8i_EU9hFRBNw8lB4oONWKFYJy4d8e-dx_N-34JZl-I4TAuyULJuiAV9mO7XfodO-1oKf9MYpi9hJouSfnIGXP7ihZJhEs_ccR90tqfSChPdVrcv0-N_5h13wzTVvwFxIKdWAEqpjiS8XPNcbcXsxqcicjjY-nKXCRUFdW_LCzN3MVBwCqoZl6SlVRheOSU6rcKx_IOMzWvef2Nv_7GPPUpxACJEzIaGpH--yp4xAX8083XTs6ciDU8--ePlgMZcpGmcPvF0KVnGtCDe4hgdkVRuC9CEB_znopIytxlIXCydusdefuYqkTE&sai=AMfl-YSEChs4CrAx6zeCm4YOZsMmaTANW-aVbmDIiFGceQ3CnfDXULr9amwf3VpvTWyNxFwOURd_SSMY7YwOABR0gRxPX5KBeW4N-7erPWiixLX3fA-uLRiyIJcPQcHvwvMUdRo60PE6FsnxJxChw8imUZ-rCvp59GSgQb1LAsJ1eZuK7cX8s-ikh82q84D6R-HGBNyP2KweNnJO4LSZ0oR86TPMUKhl2mlxGVb11l1fxcMJsXnNC5PXB2CgzQmZzfY0ZnQtNyAJ27GinCNMOcCc0149xP57a-CDZUB12ELmfCoHTzEqWFWhooGUoLhyX5j1wlNuNSmkvutJVbU5R_Snp2zcbiyDARLXeIFFTPKqPmYbdJnx167rh7L85unZPpFfaIovoOaDkXSCABZAGSOwCEu8fZsMHQ19pBL-6XV2YrLvlGSH5suU4VVNwsGgmbNEuRB_T4R7Wa0bMnApWIfD9BFip3_gBwWQRkydl4KUZBvH2YUFqNUbfQ30N8hJfhKtzKukRpgUIJBxmJEL85diM7LXZv9VXiJ4CXZILymgT5UDJG1FuzQ5xUSy_WcvRd3wYRqUNe4Lw4VHjBkvypWn0-zWlCl3IAiqgX4O-O1Adivcyt-gvEqBva4MAQJAyLtvE5cF4dGYqgQ9toNPZuQVqtIuotdnHJDiq1zMWnD9qeeB1F9LGFaDZJGgqUvQJqoo5lzkmMKLY1wRtEHCsfXqzvN98ToTvHbSs-DDDbsCjpB1imt415k-Tu6U-zb7GnJNOvE&sig=Cg0ArKJSzBQbX7xcAvg3&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaWdtYWFsZHJpY2guY24&urlfix=1&adurl=https://www.sigmaaldrich.cn/CN/zh/products/cell-culture-and-analysis/cell-culture-supplements-and-reagents/fbs%3Futm_source%3Ddbm%26utm_medium%3Dcpm%26utm_campaign%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_ecommerce_TID000006218%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D22727399497)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVejC1skPXArrKvfhgYRufkmv4DcDaNMeY53BWJYPXgiwwd3Sn1R5OjJDY1Y51HK8M5U88Q-auaJNqzZlzjg8OIvrt1yx1m8E_tcDd9GppRBcAaiKNsH3FoqooOUt2Im5WqZ6W4EIu6mkyMxTYr63iz6V-cTDGBDUHWmlZay5UG4JTtYQ1cUbLHhOBsGwfn3omQbX1tRsw-l5rZUmlhL78SCO_w6OtOasTlM4-3_JMFxb9XCBg_lbJ-dFoQ9-PE3l0XiIfLOyqsBpd0aW13lh07esGWbMdrhDrimGfdbIkQSsGcA5H6327I5gPjVPePp98VnsXrYYIoLj2B9UFFVEHinr1T-kQty15VVy-FikrjKK589IapgVG96WE09DymkXJAWfWSG1xVUA160YKr570VaOsGPdna018f5QI5Fh5O_H6q11E2x3mdfRxRKsPl-WamjsqcZmbsRqzjOy_1X8D6URACbWbTMrHJYAncnCYP4dZR3uLHAHjRjNLqsKKgtNFAPMHVY6Sbd0NuBu6tAQk6qgMw84YI0duDa8-0QzyRCCTvcBP9sHkj4-NFhs4d9cGOvvCB6owqGLztlGLP5LsJIuPXOIjBR8o9Yi2yTiGOS3Tw0YrV5kpfHlmGKTG9jYt3zWsJl7MQMpM3dEHPJizFHxvrsTUIUh4X9b7Q4NJb4obj7cM08eELxBk3G68ECAcqv3y2Gdgqx-5I4yn3N8gn_XRsAySABEqS3-FF0ztWCKY0FPwimqi1O0nLjqP2OTxNI6CA_WzO-8vU70hFSL7z5XkqW7GTB1aO3ap0PqQYfTXFOKUTJtFQoAr88UPTkcWH3p_lQe89MOkcRPDR0Mt-HjH334pkb1_X0nvp0jxjP4iEkVT3aS7hunwH3Gp3hwGdyoLWYQzsO1OIoRFfTgfxR4zp36RjH_rEa2xA-KwMzjNXXtGrqPSO83IjNkNjM4OdbsPk6UAMF5_K_-_fislMmcvRCbJlt84dDgChHxa_1ah8BPqGZEg5dVm0jfD8S0NdmJ5P5zH58Eo0kchQVhGDW9YNBZww7EGwwldAQqhfRNG77ZrxawhJ7GbrHtB_vND2YV3CFhVmw9xjr6tdFB7YNccDYZ4YOhuQexVZm9v_P_n3nxheWAUrnSdMLCdN5oA_hEJ7p39l4FymLie3HOjbHQXPT4L7EuqusaNI8RaZC7ZECzTgUf-nBjSAbDonhS8xnCDDXdCJK5nqFQmgW0rOi9GnGYuUA0TWwj2U5u7tNYtf-RivMGpaw51dcKphJHz9aXfZ0isJi9r_2rz3EEcM_n9oi0x7rQ9y68Ajfrf2oDm1JZDNFVvfmwQntumOY02Kr8UfeV8fowR7sz-53mRS6TLJbzz9_IXgxA895KG7sL8vrMVTd0vMjGclbLWKYlPrtZm09EZJGjcIjhCoLE23h3T1KtmJV4PwYEFItCwS9RRCVJWqDonR-jMb6OlwTdCpvtbvmn1WtJQYCllUuHfcVj0PaxJc0Ej-993gG6GGQpQlPN4zpP0ABXCYEl6OBJrgfV8uPyLODKl3duJmYycQE9RJi_Zc-W_pz_laYX9hxVa6lO0gm6FmPLKYhS1nypmxkXJL32fKzA2EExEXu92WtspzQKtNlev8x-hOKmvvQINJvYQ9VvbBGGum0DsJFQho_nXgPBxhuotZC2YiQsRNzZUg4zHTMUZXFhBTC18zoOK6nNZhUmCSkZ7JJI6N35Z8YsILk9TzM-FEVHRgYZ4v7Y8ZFrWo-Ge70CjF3ZXase5Yzw4K0cC7P7qt4C1hEx-fjM74UBzZNHnzx0rUpiyFamvvUnnkDYlDNOmLL5QjXFioXP3cHjSBB0gXonMR555_9WNvk8Z6qIIGlrgWOrBiX1xyd7movSvxU6BxXnNlDjIwhd8FsanOb0ci45JlAy9AEuueZ6w13d8fs24XeZK27QF1QnXC22q5E63vX7sRaTHQ-7QiE2xha5b6EICgpGIjRZGQgurLwaTpuJ1g8F93BMFzlUSmxOyjFuKOQehExzOnPc_ZuWA4sEUtn6mGRUxZmDx6UvpRD_t-qbhMRa2h67j2cNTc9hUin3FKNKgaJTps-HMhtdcj2Y8o_mSZFH652wVwrVmedcnpUoDpuWZp81VmPwEZvlN8KzRB33swJCvD1fXyLMgTMDXg_DltDb2PsCy4qxJy-_jouPJaeqYs3fKskNHR0GDMecVmYo-32W4bjhpHs0wN178zD9AHjkp70gkg4RY3UXHaX8TvuPj-NVkfJsPT-Vm5H_poGncL27BR2hwVx7VhiJo_Vw) This helper allows Squid to connect to a LDAP directory to authorize users via LDAP groups. LDAP options are specified as parameters on the command line, while the **username** (s) and **group** (s) to be checked against the LDAP directory are specified on subsequent lines of input to the helper, one username/group pair per line separated by a space.

As expected by the external_acl construct of Squid, after specifying a username and group followed by a new line, this helper will produce either OK or ERR on the following line to show if the user is a member of the specified group.

The program operates by searching with a search filter based on the users user name and requested group, and if a match is found it is determined that the user belongs to the group.

**-b** *basedn* **(REQUIRED)**
: Specifies the base DN under which the groups are located.

**-B** *basedn*
: Specifies the base DN under which the users are located (if different)

**-g**
: Specifies that the first query argument sent to the helper by Squid is a extension to the basedn and will be temporarily added in front of the global basedn for this query.

**-f** *filter*
: LDAP search filter used to search the LDAP directory for any matching group memberships. In the filter %u will be replaced by the user name (or DN if the -F or -u options are used) and %g by the requested group name.

**-F** *filter*
: LDAP search filter used to search the LDAP directory for any matching users. In the filter %s will be replaced by the user name. If % is to be included literally in the filter then use %%.

**-u** *attr*
: LDAP attribute used to construct the user DN from the user name and base dn without needing to search for the user.

**-s** *base|one|sub*
: search scope. Defaults to 'sub'.

**base**
: object only, **one** level below the base object or **sub** tree below the base object

**-D** *binddn* **-w** *password*
: The DN and password to bind as while performing searches. Required if the directory does not allow anonymous searches.

As the password needs to be printed in plain text in your Squid configuration
: and will be sent on the command line to the helper it is strongly recommended to use a account with minimal associated privileges. This to limit the damage in case someone could get hold of a copy of your Squid configuration file or extracts the password used from a process listing.

**-D** *binddn* **-W** *secretfile*
: The DN and the name of a file containing the password to bind as while performing searches.

Less insecure version of the former parameter pair with two advantages:
: The password does not occur in the process listing, and the password is not being compromised if someone gets the squid configuration file without getting the secretfile.

**-P**
: Use a persistent LDAP connection. Normally the LDAP connection is only open while verifying a users group membership to preserve resources at the LDAP server. This option causes the LDAP connection to be kept open, allowing it to be reused for further user validations. Recommended for larger installations.

**-R**
: do not follow referrals

**-a** *never|always|search|find*
: when to dereference aliases. Defaults to 'never'

**never**
: dereference aliases (default), **always** dereference aliases, only while **search** ing or only to **find** the base object

**-H** *ldapuri*
: Specity the LDAP server to connect to by a LDAP URI (requires OpenLDAP libraries)

**-h** *ldapserver*
: Specify the LDAP server to connect to

**-p** *ldapport*
: Specify an alternate TCP port where the ldap server is listening if other than the default LDAP port 389.

**-v** *2|3*
: LDAP protocol version. Defaults to 3 if not specified.

**-Z**
: Use TLS encryption

**-E** *certpath*
: Enable LDAP over SSL (requires Netscape LDAP API libraries)

**-c** *connect_timeout*
: Specify timeout used when connecting to LDAP servers (requires Netscape LDAP API libraries)

**-t** *search_timeout*
: Specify time limit on LDAP search operations

**-S**
: Strip NT domain name component from user names (/ or \ separated)

**-K**
: Strip Kerberos Realm component from user names (@ separated)

**-d**
: Debug mode where each step taken will get reported in detail. Useful for understanding what goes wrong if the results is not what is expected.

## Squid Configuration

This helper is intended to be used as a external_acl_type helper from squid.conf.

```
external_acl_type ldap_group %LOGIN /path/to/squid_ldap_group ...

acl group1 external ldap_group Group1

acl group2 external ldap_group Group2
```

## Notes

When constructing search filters it is recommended to first test the filter using ldapsearch before you attempt to use squid_ldap_group. This to verify that the filter matches what you expect.

## Author

This manual page was written by *Henrik* Nordstrom <[hno@marasystems.com](mailto:hno@marasystems.com)>

squid_ldap_group is written by *Flavio* Pescuma <[flavio@marasystems.com](mailto:flavio@marasystems.com)> and *Henrik Nordstrom <[hno@squid-cache.org](mailto:hno@squid-cache.org)>* , based on prior work in squid_ldap_auth by *Glen* Newton <[glen.newton@nrc.ca](mailto:glen.newton@nrc.ca)>

## Known Limitations

Max 16 occurrences of %s in the -u argument is supported.

## Questions

Any questions on usage can be sent to *Squid Users <[squid-users@squid-cache.org](mailto:squid-users@squid-cache.org)>* , or to your favorite LDAP list/friend if the question is more related to LDAP than Squid.

## Reporting Bugs

Report bugs or bug-fixes to *Squid* Bugs <[squid-bugs@squid-cache.org](mailto:squid-bugs@squid-cache.org)> or ideas for new improvements to *Squid* Developers <[squid-dev@squid-cache.org](mailto:squid-dev@squid-cache.org)>

## See Also

***squid_ldap_auth** ( **8** )* , ***ldapsearch** ( **1** )* ,  
Your favorite LDAP documentation  
**RFC2254** - The String Representation of LDAP Search Filters,

## Referenced By

**[squid](https://linux.die.net/man/8/squid)** (8) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWWbEJMxc8eN5Cd5oCOfuGatvOZ0SJMWlCyh-e39Vu9o8Uz_pK5h6Yw2Op1C-kh14lnABWCnNsG5gC5pNteOsqnIDkk--GdjxdtEvbjINKoHUuI4qKRMgoHF6-AhT0C01ZSkjSQzOat8q-gF8JfP62kYIxTE92b7uuBqPdtpd5xGVQlmEpk8VnWQoBu1CQlku6dem0UnFW68HdmhLDB0VKNn9rSbFdxNMXrTDgb6X2iLLkO0rw22ZYbcOr_x6qy3esH8eituDNjtVgPje_8TkFa5-e5zpDpFUoPsW1F-kiWUQ3jMfI5lILQrFoqsQJ17rEuYUCFbJwKJVYENKATMzn9Hx53Eo0CVjBr_C8ayYwShNnRe3p6EwdiYsJ8kkB-nFOULfKfxYLnbiZCEluy4Bfn7v1ukIe_srJeY0S-Kg0cDNX7iocz7oREcYXCzew8yIGuEVVPyNQP8s-bMwlsxpHaFPE9Qjb_qELOls15JSoR4rRVNoH-53u9JM-nzzVG6nIa9tvBqBP05CjAKhXEWKrvn-ousKsNf8fgNefpxBgJBBmCyNRTVSaktOZVX336mIskCUpLrjFZPB4NrfgODbKC_r-RBBf7MJEv-Rn1u9mtEjDeyGBxe6pEtwUOjF52MmhR1AYYdg2ANbQNFk_ornhK3VMhR6ipPmsiVEi4i9olEVhyyViVIIqjU7qgLZMW8VxdA-5tGiihNrsy9ipY6CpAKnQAF_DjGJeRb8Pj8sCyIWORLPl7VM5VNE9yhoELVKa6er22-4X_boEa-LB33E5NwJaGasAHRN40lKZD6BEVK5YVF0QEyKYjWOI4EpO9H-lYd5MymY2wd1duz26J_3o_HYGW2VsqbMXYSfat2A3AMoRSPpybBEeHRbPhCZkhYxiOaByEJx56kPeTwweDd5b4kRaw9nCPk1o1fd3H2Sq-EnTXexmDyk9h_sRtmd94dlA7yDhzxmDDZ95U-5EIUKIy6PZkxe8e5vTsqT7s_o36mXmE0N4xjqv4XiJTytTGAx4PEamBWI3IYGz0HaC_TqGjA85GtvbChUxZVMpz2rwmtJsx6bZwN4Ai4i1IG9WG647DwxYb0s68ZJxKYMqjkbgrJwQ508vW5XWxcm8D-ksSeCCsUMMfHjc-COzhspVNZjaKBINhcB1xlzVMF4iL2jdsZObBGl0CO6qSr1NSZhjmC9Bp3SuFPIb2DGewacYj_z3-0GZT66KruhXe__cBGwFDxVqHp6l0uBuj9FwYnZc1lGFWuYzg9E3h9Ig8vDN6TmLu641tz8dkMRtlptJiGcJkGDqegslWdBPecYHRfvtLwWaADmFd92znt8G_0_LeeDAEk9Ku7uZtbWTRjNQv79FcsShvR4VRyt78zR0enc2OQm6iqTxl1-8WD5SLxjYGenUL45UVhyIfE6o3UOz4520riBiLlh4f7Ss5zm7mPAOnn-trSsYZxvICMIODkAA4CAj89cEWG4letTY2iPCK1GEqqfxdgpyvrbsXrDiIV5BPQ80CZBMmO-NXTqkMX3YVS-wE5kL-mGdWtNmf5KCh4PdaG07Tz7dN5yk0DH7chC1n1fnPBgcw-mMovEIdX3458hLlJlO08Zl2_yeCYTLua_3tUjQXz5hUT4iYPpkdJwN9izTwCQjdWYq3hdP5O_UKgVXDvU2nUoeBZqAFm5zvZuDcPZiVlJt-ctkSn0mpJiZsJ3N4EsDEhFn5hWYZgr10QvOet3cJk-Asm1mo4DFiOSlse0Q_wdQii5g1lhLcYsnQi_lvr7ronigrvO_Lk9G_P0bn4bVm_IiEZQuzSALNe-mWQkEYi9-0XZzS_q8jBE6ejWSc-5lujP6ANvzxiDcd5Aun4aShzg38qwSXpxEOuCLQxoHbZgSm0pCd2mjlGeDBLqFWpScNX2YPBS5Tz2YOHO4Rdl2m-Rge4W2WHEkJZnBMwPhLWxjXhOXkl04ycpSHxR5UzH1ZpLwewvr7TJYOTXnudiirffAAFb1pi-ZEvFXHo8IzFg7biaxZv5ZJRKSpIdkvtv83XWAjThfRWfffx5M-fL-flig2yQecvQMreZLP4ywNbk2le1Cb8Q0S5JhLnQUeMldvg213IiRSVP4oGLXQb2YXKzsA74eythOdZ29hqBVGQl6BHEY8ebBFava5IDzzykcW2QfPkjZnTOJ4UmV24UU00xilZe9uRvAC2lUHx1qsEssacnJxPoRW9NrfkAE_wdXjJ7qU5jAuhrtHMPEfCwFpaSwPCdnH24aa4iFUiWX8UA9e5dRn279U66zNLowoopOwxwNChoFVFWW9hg68pmKW4uYSImWXD7Zha1x5LvHBbYSIEHLXJkyKipnc-eon9fVM0zahrU5qZ00DNWI8WnH4Jc-wqEEubSPZn1PjcxytTsyjyusl2jJzenoPqiWBKM5PCOlhVKOWNQ&opi=122715837)Learn moreReplayLearn more