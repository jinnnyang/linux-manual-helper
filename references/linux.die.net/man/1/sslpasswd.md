---
title: "sslpasswd(1): compute password hashes - Linux man page"
source: "https://linux.die.net/man/1/sslpasswd"
---

# sslpasswd(1) - Linux man page

## Name

passwd - compute password hashes

## Synopsis

**openssl passwd** [ **-crypt** ] [ **-1** ] [ **-apr1** ] [ **-salt** *string* ] [ **-in** *file* ] [ **-stdin** ] [ **-noverify** ] [ **-quiet** ] [ **-table** ] { *password* }

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-AvhZPgzcuS7ZgkeFvMjo4ObUsGwH8EWzs8cK9KOeCDKSE0medS8hcPc_0f2qvTdxwXv3yQkymRqJ6J7mHvygg7RS7lTCE2yH3V3GQdcXYoV8rZL_A)[![Advertisement](https://s0.2mdn.net/simgad/4472911571469195217)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsthgtbUGBrFtowC7RHULvjoBoa_MdxTmpO4idcbw-fgVPjr7Vkd8JdXqpMYG6zdpEazsogDY-bnsHZPFHqd3KvxT31Z_no2AglmBga8_qpnLJ6-caTAx_aiVRIvdXENsXhcie0hwpk6-qLBoceYsjndNLJmZu16xNaNsZNRH4aAPRSJVFrJTXzOX4GUhFCjK0ni5qCxlR5-U1uMJ_og6tQi-tcgF6I7UsWLRkoktv3tXFj5or29lIPYWdEBrL7Ud8aH1QrkK1AR0G1hb9aL1pMcMbcNk4l6vr8mRDpSz93XoIpJQj4Mj9qMUZfgNR4jYraGzSJ4tGV8A3P6RXduLinXqqx4dJGBWHaRiv-mefpg2-XzGqx7rTGF9FmgeEBwb6if-N0PW1GZalL0-HGz0WfZGOMqAInw59Y5Mhaw0QKyjNarbzZ__U7KyegPj4dHTunUnwhDEC_3QCq4Rfdra3lkVFAURecBO16Ley1ZE6mmdtsEuiFuwhPdRs1K4VWGOL8M7TUSu5piKLf4lRgFaQR8aCC372B4-WF3ElChsncmNCG-x7aMQucTjwSp4mZiaZxrRZK3lRNmHCJwQVstPnYwYdtCCER2syMEAwwCx3tSUf6I9z2AGpqyCH0J-34aYdaGhJxItDCPvK0sYwOQKO04zR41xFFeeFOF7MzwlXw52MyPWVCBmfhih3ZlpTosaghEE2DUsydbEnB3fd2jvstVvkIR7JcVA-0_UASM4NEONyBlATrj4DwI7zh2reDTL7jywu4ObIReDm7g2r1mbln4Z0AktEd6dhgDI0eaiHQlGXlVsqa_3BQXvaguKRir4y5MutEs-yW-sXRoT3bY1yosSuhcrRum1_QoUsRRy_ls7MGnqNQ1RbN8pjmJwqNPTPm6l9zVk4GZR-72_ggr68Tpfo__xWDSSzSu4s4pf7ojQKXvAzm9IXp8FvD_IauWssVR5RFKtU-AoMHSo3w7CdalGMwipZ3ia_DVwBWkKyghQVvCo0QNRq4nQx7KN4VNkOgCWlv8czUTmQ6b6xKSsE9sbbI5BvS5f0HfaQF6QAEHhSiutJKMLfYLZku3SvrOr3Nsiy2YfzJCfClfbBXmidjnj1woYTjEnnMJ5E_0W5FOtNZ_gkOTD7zHsN1Nc5eiLpPnzoq_Tw43zfbdabU9bTvfor0m4flkjU2eVLBqdKOzHf1vyD7C6g6Ijkbl82h1B4poTcsQoe-uRD4HjcWwTL-iCyt9OOY9FSucxpxpqu0kDLWWK3-50vWvLvnf4rSy02_7w6VcNmvUjHyb_lGi2RhwW8yCzdRc27rnDHx9wA-gfXlE4_1vuo0T_Bs6_qCvU5X6HCIZFNVvcH_IRmBDAFgrKUsjypJLXtDdbmL6YbVGsGFnkhnqc_zXWzw_qfrSvUHUihgc3zcdom7kTokoK4Si62f3o1nmeZpL6uxoiDNZny8uFQR_w1zCv8v654K7ZhTW_s4Z9x50mNH5X0g68ncBa30pgPxaRhAyPw9rxrTyPi2fwRcUbNgchjNu4e_6fIShupWel4HEVDgR8ErDzUZPLNixwKV-b2cj-8MJAdtFH8MQgg0Ox0lU_FCfIJssb6HksMFL4UbladK88y0IKAUIsvd5ub6HLjLdzyip2ndZ4MmU9OLZTVwZQQJD49uO-oUXAwuSFA9CjhrLKeqoCZ6RMlBudSohgucrJC2_SfPzXmWYMFzB-SUWD8-tl2TAKMgislIBdwqSP0F9Zh0pAs4n7V6Sae_8gjMzLo4BxVtHSTJ6pqddUwsgdGL3nNR-b-z10P6YlAjpBCuJDrncAZ-5SgaGV2BhZqDWFW5V8697Rp8r&sai=AMfl-YT_OyOyQ-6U_xddEJQubJi7f3qE9i2gAkIgwjXlCUSREK6uIyvwkRu5YzxBtpUrW9wSixkRAncgm6MlPBNnSvyIx7PtRod7fick4ZOFf3DYndtQHPRNQl81fx_vifcetyJdBQhAHhBLHn2n_3785wbdmxUi-PqnPy2KyF0pI_4SLswRyglYCuwED742ViksDEeuoISCOzqOFhxRjxm1tgRM2auUoxPRNF3AM7B0nnEQGbJFU4X1mg8iGTiHHAx0Vp6CbtRqWAgAcLun7hH54PeCPfm6XjOxSgsXPlBLVivgugVHDJ859qN8zfxAgwco2KH3vWZc3oq9_BYAm0rDrMhGmJoTWDV65ycQTNz-rKO0s_fE2LNvkcoz4b9EibayVEsYfJwlJpzXDAFpy7-vY1N4iFxmtw8bvTe3omvyrbNLUP5f9aI43XaygcXZRKIXxWwE8yBOz9MiofoW8cEZ2l_G9_xQr3ovTKBBf4wmNBDWqZj_9nrZGaTtujI-8tT1ay33wjP6mEkaPFsQ1V6ps55M1guFw6dZ4eiqp_yco-6ldpYofCg-QDbBTZ--bJVUD1h9YYl51-Zig-FBkg3B2HILHSxd4_KWrS-nDvYnY1KEow9i3EeskZ_2EMQNbTK63dFKZjldSdXn-I-I4MT2ALWSohhbB7I9mJnmbH596czDvAW_exSobfbFHaTeHxjx9URK9MeGBs-f-zOpPJMT7CL9vO6bXD7IS2Iu7EB_j28IUyZk6QnHbuMtNCNW758&sig=Cg0ArKJSzHyZJOWm0hXf&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/kampaniyalar/yerine-dusdu%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Dyerine%2Bdusdu%26utm_term%3D336x280%26utm_content%3Delan%252C%2BYerin%25C9%2599%2Bd%25C3%25BC%25C5%259Fd%25C3%25BC%252C%2B50%2525%252C%2B24%2Bay%252C%2Bphoto%252C%2Bpm-03%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23801952180)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskURFfeqQKcSDSZ7ufi6dQsiqm1cWT5TAkLMPkT7Y-P2c3OuKX3Vafh-AVU6mmuHIjTK7f564RT-hXeAMfT_iX_fTk1RZr9AhnlFc_vG5DttME4aTjlVkPYYWbEbOvwLCTVBQFbyLOrO6dMRvQ5ARe87AX64RVaAjJt8QJ7AhjQTG-pAW2vTHAX700e9tXJJlRhINAenunKGjw91i9KI30mUDO3OU2cRPOwkbsEP7TUFJdeWw3wxkPnK09yc55nijOF-xYPQNYZ8t1JkBcoA7utvkvgtL1dY31bJmClCMRImz0Ra2AofHcZdN5SYvmBXrmR4GiLy5duI2To5202X0CU5oFaiaRrAH8xwoGOqXSGOTmk30LpxXIcSG-JheAXX6YcMIvFoTveRzTP7MncVNInDuqCeZqC9ZM8NoLiPjDw0yyoeKpOABI-_SEB0CqLRsXydiyn2trd_71DVA3z6b2sWMgPGRXfPhOVbaKhZHpWjzTrckWag2z3XSIa1jVD3rJ1uGEaIDG1cPBH5HyGTnuIiIzatPPbhJmkhc8uSWnKcUCw_DpKoC7JEFHUnk-1Dy0BDhxM5IDbiNt0fVHLUtm6Gegy4EhkZvKtNdKNfTt2yEh_S8bCFI7jjkIwNViB_0w3yrltAjje1WhIk010zrkF9h3A9Lf64cseSv-FL5PpZEbmaG_CViX_hjxdJ5k9U8wsdRBYbojXOgJJwQbRFiqsv7ZtMFD5r82Kazpa9ADh3yfjeGMYMosfkugEojXa2gx0bZNuioFJCkIHPaVxUdiYhjkQOvflvx-WmCwNOrXtgSYKwChPn5f1675FI8pUDuBWCRtohwojwnWBjdcdlCy_-z7VA8LywZivizKe7FsNCnSs9l9-rpJS0ZgLN39rCf656qdulUSwShlb9IiMOeZLCxV4qJxPYrQCfZ4xTvttXvaii_Ma0W9_SNKizpLFav9HJRcO_gQ5FgKFeErYlwCavcwZd-2rUn_rBnwyMzSJERGIi5ODQVAhph5pncmpoOK8yOdypfPaqyAee3lETPyNWuCJlOYQ5UfrlXd6uS0pgTcNBF9SeDb4htVE9CtSMexC93UDQlSkdhugTXNPxkqboZLisT-v-EJipSqJ1_2hKwqB-pYDh5MgsBRLXemIGgphSiPe_DdtDIhLrbYg_qdDkdoAM18TiV6XU0Ot1gWmeJQcG-XHLZ7s57Aav9_j8bRHfBvtzIzYtr-Wc16NAF_-y_OHF1Ns8fedpMTwhtsz9BBGuCTM7H6OWxeI4xD_vh06KhMjoInQLgfVYuxeK94CUgjpmSk0NGSAW0RmdA9oPXPu-WqU_9ZLLg3kNAzd4Z3pS1mPlIZ9RMKpLT-uNUe700N5x5JHTl6f2hVV8YFGZUE8xDcHEdZKyT8w51Q0R3NQkgS-7rqIt4e3uSmJp71JxQZ5WxOYeSy4KBEizXT0MFrpB32OWSnnvZLVMbLbZyN6RmBUcBlXbn2eerd-gMx00i7Ncq3SQTPAgDc3K9_FVPvkJjmXjLductaKytVFzdj74PQVFwqoZV0VXVIzXjh_AurydaTO5VS2Xxdt-2sYHxR0vi68V4ma0ZRNYNx9aOGsXoBpyg_KiMelE2BzoishM2INjQG8XjBuU6IQ1myJs4Mv103_RsYSOowBczzrqqjmv9Os4akrXyIxoZxDJfu7LKLjiqq2hgoYN-RG332e476ZfafYf5edXs73F1u7k6vItgp4s5xWz10tgN3P1LmceaBfw4eq2tlXnk-QPjwh_siJOQsioR_BQIFimxWnmzNYrjTMoPGxH3-hZzK0asALMQs-kvPM2HPVYBuWW72-GLspFSg2cQsL4XF9Koi_bFe_fvwMUqsgHd86yUMGZIk7kFaBN5Sq__2DUpsyVSsM691ynPp3oUIvJXLNC1f1oA1CqXmvapuTE4oe_bnlvswWov0UVBqZI11R6xpr0K6mzBkxJ4qvOvT_TtzCPz2VMYCJWR0_LJF-Oqrz7ImHfAQZ7upbMQK6CPad8tsBhYdiA2uF8IOBdl6afMsuftHq2PfCDJPfPwOOCQjIg58Bo_d0SpkTqJNWU6VCwSw6TIblworAqAQGenVz7FKymPkuO-mogSF2UG0FMn5w4mFrjYsLgZPPBTI1kwrvKKzMWSzX5aamJIGZGmd33EqBEh999ABt9bfpxRzPtz7M4gHLIxhHYRTkad7_FK8fdezR7sbIkj0_QQTd3jy-A)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRn547HspbgAXE6L1BcC_CuqJgb3AuSC1mu_wEeEYbvENBS5uVnVPeRdbZ2t79IZ1eskZtRXpacUD27c2e-2zpJqEvGhA)

The **passwd** command computes the hash of a password typed at run-time or the hash of each password in a list. The password list is taken from the named file for option **-in file** , from stdin for option **-stdin** , or from the command line, or from the terminal otherwise. The Unix standard algorithm **crypt** and the MD5-based BSD password algorithm **1** and its Apache variant **apr1** are available.

## Options

**-crypt**

: Use the **crypt** algorithm (default).

**-1**

Use the MD5 based BSD password algorithm **1** .
**-apr1**
: Use the **apr1** algorithm (Apache variant of the BSD algorithm).

**-salt** *string*
: Use the specified salt. When reading a password from the terminal, this implies **-noverify** .

**-in** *file*
: Read passwords from *file* .

**-stdin**
: Read passwords from **stdin** .

**-noverify**
: Don't verify when reading a password from the terminal.

**-quiet**
: Don't output warnings when passwords given at the command line are truncated.

**-table**
: In the output list, prepend the cleartext password and a TAB character to each password hash.

## Examples

**openssl passwd -crypt -salt xx password** prints **xxj31ZMTZzkVA** .

**openssl passwd -1 -salt xxxxxxxx password** prints **$1** **$xxxxxxxx$UYCIxa628.9qXjpQCjM4a.** .

**openssl passwd -apr1 -salt xxxxxxxx password** prints **$apr1** **$xxxxxxxx$dxHfLAsjHkDRmG83UXe8K0** .

## Referenced By

**[openssl](https://linux.die.net/man/1/openssl)** (1)