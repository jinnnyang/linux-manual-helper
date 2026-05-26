---
title: "lslk(8): local locks - Linux man page"
source: "https://linux.die.net/man/8/lslk"
---

# lslk(8) - Linux man page

## Notice

```
!!!NOTICE!!!   !!!NOTICE!!!   !!!NOTICE!!!   !!!NOTICE!!!   !!!NOTICE!!!!

!
 !

! Revision 1.29 represents the end of life for lslk.  I don't have time !

! to support it.  Please don't report bugs to me.  I will politely      !

! decline to work on them.
!

!
 !

! Vic Abell <abe@purdue.edu>, July 11, 2001                             !

!
 !

!!!NOTICE!!!   !!!NOTICE!!!   !!!NOTICE!!!   !!!NOTICE!!!   !!!NOTICE!!!!
```

## Name

lslk - list local locks

## Synopsis

**lslk** [ **-abhnOvw** ] [ **-i** *i* ] [ **-k** *k* ] [ **-p** *p* ] [ **-S** *[t]* ] [ *paths* ]

## Description

*Lslk* revision `N lists information about locks held on files with local inodes on
systems running the following UNIX dialects:`

`
`

```
AIX 3.2.5, 4.1.4, 4.2[.1], and AIX 4.3[.[12]]
    DEC OSF/1, Digital UNIX, and Tru64 UNIX [2345].[01] and 3.2
    Linux
    SCO OpenDesktop or OpenServer 3.0 and 5.0.[0245]
    Sequent PTX 2.1.9, 4.2.1, 4.3, and 4.4
    Solaris 2.[345], 2.5.1, 2.6, 7, and 8 (excluding Veritas
       VxFS local files)
    SunOS 4.1.3
```

`The lock may belong to a process on the local system or to a process on an NFS client system to which the local system is an NFS server. Notes: Linux
and PTX 2.1.9  lslk  don't report on locks held by NFS clients; Solaris  lslk  won't report locks held on local Veritas VxFS files.`

## `Options`

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DUGfT940Hf4msdfeM1QRlMRfMyCrb9QfgeY3qTVrsoj31DLYRTAqOA6wvA3q5FJS5mVEO5mxaLxGCVzm35B-ho5HuYYPCFy0cCZ1ZwGv-VPYa9Bv0)[![Advertisement](https://s0.2mdn.net/simgad/6492130996153379159)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvRLTZbFb_NCpQIgKBxiRrD36rLeGEuOoIzkppzW81aWnmrLOZHG6YPWz8QE_QWpy-9ESFs7_ciO8wciPQAWUoxgOxbkBElJKiVYELjfmpJHeEPGRC8ips97nJly05aIR_-OXBV5eeyue0-9VnA7Kv376NBANRO6mHiHgUDenvmXP--W-9lMUjYClRafIaZx7MAhzz7Mi3WNLkKHfN1DVSMEn-lrbJjw4Z8y3mkCzpO2S9oOrSblJACWps8F70Kd3ivdV-iuqWPdlPjLmJDGDoqpeSFJxkKblswcJEeoh2PxF__aIikv8Ud3WQMYO_zu59ieaZDv6Mfoar5geeN3kwe1YLgXrgUenaNpA93J5a3nM2kltgpXLqnyIcMubJY6Dhyug1rNaSPKYUlgL0OQUG100PV_xRr9WeFEdlB2bCsb6MJtD9E5PvwAmzw5DGOM7jhS47i3sQrPQkyoliNsbwKg9QBTUndsYaZSgdorEtjFs2Asg_lgbUiHYTjgGftE1ex0VSeNZdJ3dzj_8aqg0XByILXUCCtdhtXXrfy87GjRi57QW2LDJoWIgfL8OJkfMJfOeB0raCrBRFFvZGxy64S09rlfHnBLLbmszSiRTeK7oB3U6W5M6gpWgVvTmJ0IC3mum6ygLvYGQxiK86hTfs6nHB3G8k4hn4lZD1W0nsZ6gFxngej2WDkOfb66o2UoYRTHUVwimn9nZCx3AxyIbabbCYnJnsroT99QjcaBpEI4gT3LWpv_7T3SWnUSR9c4fXLvbf3MDjoinYHjz-V4T7sPBvO2BtiehksC1kdWZ6Yk_4rJ5uu-mAqF9I37OxB46m-UV5milZYYutyRbNlBe0z8RLPPY0YpXI2tYI7Sa4ioiiDiRZU7-Xd_Y6y--SrBD-Xj_4Q97uYo2OVQAfxxUBU4zToUSZMfojrw1FZI5-oDGB2MzmbA_Z4cgXNerb9knoIEV1FiwhpLyMKDQSJN9cO-reWNmZV1AK0XAw1jRpxH9IW-4cl2RNFiZmOkUOFIDEVI25ITFAldXIe7RSPzMi6yFLkmMLE5H9YkFaRoXyHO5LcvEjk8VPI2o5yIDjvfU9N9CEqGJdUBlRmiNUDB4p8AqT_VbXORNKNnVssn6EkHol8esLBaIDm9FQPZInpbyNLIuhUpdJ2DvKGX05mkSud388ik_AN6c_BVgepabpJdvvjybdKi-WVUiohtbYq1CCOaWds0CRgvO3Ox4oKW-wYwnOGw0nW3G67hXuwlZOgKvtIuD8dbCTESpmHVc6ieip5JHzBPev0Ltpe21_isT8KLUPiku6bGJrY5HSte5SvxsNkJrkDqYn7wm9okAbkH1KgeASiTJlmKxE-OpV-HoZLF2bZlLjqCb_Cp8oI8LIKwf5_eSIaYrX7h6DMFhot08o_5_EjNinUghi4cka9zU3Ae6E2WtBlXdVJdbeNrXsejBcwSttS1qtde6tXWv9YWq387LncSvP65B6UbGiG9rqZS1j4M4hBsLIhH2BijK7ehUq4q53Fr-0GAASr1ojga9dyIEEiRz6hXrhp_JUHOj40BUtV5CFxKU-bLwrE5Lg165Dif-Z9TsSIaovses2YUvhS_4dpZoNTMdl51y_sAMfpMepiirQ62R1Fq8y4oMjanhoQSdX_TLltqejWqz2kKe3wqsApXB3k1zAMUHEZDRM9f051R9sg79SzejJcjw8MBXjgXR5TzkfiywGja8NYc3kCohmqVOkoRoS5f0sIboVe2vYDBzHGwZQsTuPCz70eYYEuQMSBgmcQo15RbhRjO96MnBix1q01xQKZrM8fos3jI0_BnmSmip0AgKAN8a-RmcAd2bK48-XRiRCW0YU68prslV_7Aivj7pbhj9p1grDtEn7Wq1OOsmsxexw5mkeC02EmOIYtS2eEkFNmBN0QzJVxnJ36RJjuVPo&sai=AMfl-YRfpWwwqxtCp4Bfy3QgLbKT5z3OSPI-YjFESVH8hOFaf_PrXmw9TKdwdw8k2VPCXuD-S24r-YasX8FwMxfztkuJnnTNOQ8GbXwKGBPWGEGlgO8v4dD2Ac9fQLkuhbWXkjCI-As4YuxczXEwGId0cggPJuuXDOzM5TjMkAfTzhz3wBHCFPvfKz7vY-vr7Cfnl4ewOEaMHYIBV2s3p9rRVsDgFroYxfVaOcYJhLoS-0OUBj66-lLRGW3WScc3aDVGqAqR8JkO7aNWFO5wYt9ipJCwKlXBP57Zlzezax3d8i2swK1duHdufLOTDjyMZN11Sd3gvoyfm461P_ZIlCXWELMBxSTY_In9-m7LxsfVkPiCLm0VEwcRsJ1YHwmYprcLKpqs_C0KkdlJ2-WO_6sdHtOvwrbnAwIi-UGZGOaGBchYLF_fwGLy_Fwo-eROOPjJw3BZHolbPz68v8U7-TAGDI8mnumT7ae3-tvUkY2NXv6JO5OPT1x2r2Lai2c-1xfDiLr6jn5GVN6zvbCK98cZ7kxR4XXaa93ABX62F5ExRc_7SAN5Xj2oIYaDRqVeHspjQmX6bVH7aGOkhr1RpG2j4n7CGBhbvjZqoc1pHFDpger1HWVHVu3Lq2Ez_O0TitkTbmPFqaXzYApWuxl3uEIp3C6VmcrG_qkt336BjUzVK7afXpZmRNUCBj4vB-wI_Pz-RoJSjxL5A8zw1vTtPzT72RK6ev90TrM0blhEta3u3Pp23btebzBuk0pKLeCv11U0Fzw&sig=Cg0ArKJSzNihgvtM_Fmy&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaWdtYWFsZHJpY2guY24&urlfix=1&adurl=https://www.sigmaaldrich.cn/CN/zh/products/cell-culture-and-analysis/cell-culture-supplements-and-reagents/fbs%3Futm_source%3Ddbm%26utm_medium%3Dcpm%26utm_campaign%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_ecommerce_TID000006218%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D22727399497)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW9xh8cpsoheaNBm0X8cJZx2EsWqTo2Ex8CaNJ_gcC7pM_V1ZuHIEZKugSWX2nIXiCoxowQ6pdFa0hwgcyCv2WOY2jfjzVKPX5Y-2ReFwbz20WpPshNl2Cdqgb16-Id0b2gUIyuDzDDyr9WnIIoI3DMFEEBSxaXPYnfg6__A6e3Qw0ND9C7lXzwlrDyD7rb_BCawGVHn7tcjHq_ezJ6adOiJD5BOZb3OiUviDzMrOX-PY4KJlm4ovFrH3F2CIBBTO2pe3mzkHwQkDlPFRFEmqu40WGnnAGa30EkUTS6gmDZ2-gX6NnfZZV7lPfucnjZT_k-u85ESNsL08ehzGMINPcaKypbL3WsF6rf8fV-zg00xgO5HALW1D2MW0hPGAyiTLL1SknKfrH9WNkdeTFhdgVuIDjOlV-g4Ca5QmwUpwyPfmhssTufRof331KiByA9NzuGouED9kO6Oo60KkgWptS5KqTHL0uJOOJ9yN_Y8mhqZwKX-yn8mUdUFEqfEHkK37628iaNM-pvjk_x1gnN2QDH7qeLyK1d35TndiRzVpkghRjQNjVV64xqM_i9MCd8O_MGNiC05NntiEVCmLBkw8wFIWFXGm-jciUHsMtCl6uYJcJAecZG1tcZFUn1cVIZ8fKBOVTg6bpe1TwfwKqiqPrQLRaPnfEb5C10xuHpLRQWU3wwdDsqMfpl--xqXsX7YDl1JCCAVfT55PwtjOqqCSFePjl0o24arrPyYpo6aMLkD9Z7RgO8ehMrSzAxBqI7DBJHuL0RwY3uWgvP-CGIOQjSfOIDGppcudjVzkRk-UIsWSMYZu4thx2Ozs_aJ9UBLx53hKm0YM6RyrZkHYBDX10J-VLKu5hCXAZfaUFMAc_d1lMpTxqpirt5BdxLsWb4BP3dbi2rihsxiuHJFBgfjX2nXT-5YkzwWNl6FV7nvhe7_vvg_LFHc6Sldl2CKzhJKhqwcAGv9cg2lGF5DwovSO3dKIbKUuTm-SkIQJ0mn0fbI6Q1vuZSNCE1lkX1i-BJMk8fTEgaDu5zlg3vA4LUEwPTcARNrHaBEPRLrzmnj5M5VFxPvUa69RlZgF-gSrqCjOCRavvkh4fIjHO2YB6v11HN7hlou-ljRKEtObALlrE4GHPfXsy8TBCUXc-Nx_hfpcpMRCj91eg6SRyh7U3QhE_IWU7vL2uh4yRX0l_ALnUs9kIW9MIbSnWROFEZuW5m__G8S87tJqhKv_nMnLanvLGwfZSUThZw1rLojdd2aYCwWuSb2-F9GaXNowCRizturiAENJEPZNpQZh3yPwmNH0Umjy8ru-iuvmv2RU9DR9_hogS0WCY94rwH7Ki8Gb13YwfiHRa5u5kE_1sSrt72GfXacCm8y8fpKiFHxfi2VALLLRgj2o21BPii7-1q_vZivGXgEvJwsKLLfqXyFgqslw1QZoZdyHaQ-5xRAdwbwJXyb_aNXtLM1fxSAzExmH01kqJEKoldQN_Ro8BS_8tZQBuw1n5_dVWUrg-40jcEISx-HZ_lfB32V3InvC2LhImuCThug3ZFwC0XnEZCps_Qac4xzq6QRJA2jmK8QSSdQIHOfTwqQfxMkSgxDda1PgxKDDvYs5pKlUYvkwHJYVPoaJd3phY7ZcBCyZhdRjqueueLMN--hiV-GK9BGrOu2RU5vr_HupKS1MVBtkoJdy4ytp4sRDyoFVy4QGrurei5GnPy2KaMA7rWrAlIA4hVUj_ODZMWWQIhvNIdtz270r11Rxgs3tgzmtL_91PiiEw916DkSotZHNz3hMly0PlHPRSyAHWnZdxHTondO-RQrddTDd0fqmi40e3JnNRhoryGLMTE5rwEJo6doq89rNoPT1iBmjzIlzKDv-zTgg5ifcbG9mGe-jc3Zd2Ol8HadMJJlpQdvVU4fI-KtpOQXfUxh4kfJSMJWgZDV_Pba9Lt0V6nmHrTrlZFcRBByu3dVpzrhchbgPP6tZFWO-Z-rrqB9i1aGGcETPRhXO_79sHlRPfTHhYxHPJ17WFFpWRTvHJpDU9AnmN9P8TOt1UB9HBdtj_MrMhpj5i15IPeIz0uhyEfrVkYY03rnV6PWCX9dXYq8_28bmmLgHn0ur6Z--Qc3NG3cC51uT0DWMKKioeqg-XbRssEilPiGGZ0Nk-LE3Jrp-kOke2wAzGHFh2h_6vhefWSdfpVB1yJBRfG9LawLIuQybCGLlFzWT5_A8Q8Nizzh6n7vTRApAUcVnO0w5ziVhUfzJ-Zr8L65GXFtcpbzWRp-riGkLR5x7E0Ko7K6-eR3Ij51uwp7j_T_AnbVTOLiYkZ) `In the absence of any options,  lslk  lists all locks associated with the
local files of the system.`

`When selection options are specified, the listing of all locks is disabled, and the selection options are ORed together. Only locks meeting any
selection criterion are listed.`

`When the  -a  option is specified, the listing of all locks is disabled, and the selection options are ANDed together. Only locks that meet all
selection criteria are listed.`

` -a `
: `This option causes list selection options to be ANDed, as described above.`

` -b `
: `This option causes  lslk  to avoid kernel functions that might block -   lstat (2) ,   readlink (2) , and   stat (2) .`

See the
: **BLOCKS AND TIMEOUTS** and **AVOIDING KERNEL BLOCKS** sections for information on using this option.

**-i** *i*
: This option selects the listing of locks whose owning process is on the Internet host whose name or network address is *i* .

Multiple addresses may be declared with multiple
: **-i** *i* options.

**-k** *k*
: This option specifies *k* as an alternate to the default kernel name list file path. The default kernel name list file path is listed in the **-h** help output.

It may be necessary to specify an alternate kernel name list path
: when the file at the default path isn't the booted kernel -- e.g., the default is */vmunix* , but the booted kernel file is */vmunix.new* .

Unless
: *lslk* accesses the correct kernel name list file, it may derive incorrect addresses for symbols in kernel memory, causing it to fail.

**-n**
: This option inhibits the conversion of network host names to network addresses and the conversion of network addresses to network host names.

This option may be useful when the host name to address translation
: service (e.g., the Domain Name Server) is slow or inoperative.

If you use this option on hosts whose kernel lock table contains only
: host names - e.g., SCO or Solaris - or you use this option and also select the listing of locks by an Internet network address with the **-i** *i* option, *lslk* will not be able to locate any locks with the specified network address, nor will it be able to report network addresses in its output. The **-n** option inhibits the necessary conversion of kernel lock table host names to network addresses.

**-O**
: This option directs *lslk* to bypass the strategy it uses to avoid being blocked by some kernel operations - i.e., doing them in forked child processes. See the **BLOCKS AND TIMEOUTS** and **AVOIDING KERNEL BLOCKS** sections for more information on kernel operations that may block *lslk* .

**-p** *p*
: This option selects the listing of locks whose owning process IDentification (PID) numbers are in the comma-separated list, *p* .

**-S** *[t]*
: This option specifies an optional time-out seconds value for kernel functions - ***[lstat](https://linux.die.net/man/2/lstat)** (2)* , ***[readlink](https://linux.die.net/man/2/readlink)** (2)* , and ***[stat](https://linux.die.net/man/2/stat)** (2)* - that might otherwise deadlock. The minimum for *t* is two; the default, fifteen; when no value is specified, the default is used.

See the
: **BLOCKS AND TIMEOUTS** section for more information.

**-v**
: When this option is specified, *lslk* lists version information - i.e., where, when and how it was constructed.

**-w**
: This option suppresses non-fatal warning messages.

*paths*
: This option specifies a list of file path names for which *lslk* is to list lock information.

## Output

*Lslk* lists the information for each lock on a separate line in the following columns. (The columns are dynamically sized.)

SRC
: indicates the source of the process holding the lock.

If the source is a local process, its command name is displayed,
: or ''(unknown)'' if the command name can't be determined.

If the source is a remote process, the host name or network
: number where the remote process executes is displayed.

PID
: is the Process IDentification number of the process holding the lock.

DEV
: is the device (major and minor numbers) on which the locked file resides.

INUM
: is the inode number of the locked file.

SZ
: is the size of the locked file.

TY
: 
  is the lock type:
  
  ```
  r    read;
  
          rw    read and write;
  
          w    write;
  
          ?    unknown.
  ```

M
: is the mandatory state of the lock: 0 if none; 1 if set. (See ***[chmod](https://linux.die.net/man/1/chmod)** (1)* ).

ST
: is the relative byte offset of the lock.

WH
: is the starting offset (''whence'') of the lock.

END
: is the ending offset of the lock.

LEN
: is the length of the lock.

NAME
: is the name of the locked file, if it was specified as a *path* argument.

If there is no
: *path* argument name, then the mount point and device paths of the file system on which the locked file resides are displayed.

## Blocks and Timeouts

*Lslk* can be blocked by some kernel functions that it uses - ***[lstat](https://linux.die.net/man/2/lstat)** (2)* , ***[readlink](https://linux.die.net/man/2/readlink)** (2)* , and ***[stat](https://linux.die.net/man/2/stat)** (2)* . These functions are stalled in the kernel, for example, when the hosts where mounted NFS file systems reside become inaccessible.

*Lslk* attempts to break these blocks with timers and child processes, but the techniques are not wholly reliable. When *lslk* does manage to break a block, it will report the break with an error message. The messages may be suppressed with the **-w** option.

The default timeout value may be displayed with the **-h** option, and it may be changed with the **-S** *[t]* option. The minimum for *t* is two seconds, but you should avoid small values, since slow system responsiveness can cause short timeouts to expire unexpectedly and perhaps stop *lslk* before it can produce any output.

When *lslk* has to break a block during its access of mounted file system information, it normally continues, although with less information available to display about open files.

*Lslk* can also be directed to avoid the protection of timers and child processes when using the kernel functions that might block by specifying the **-O** option. While this will allow *lslk* to start up with less overhead, it exposes *lslk* completely to the kernel situations that might block it. Use this option cautiously.

## Avoiding Kernel Blocks

You can use the **-b** option to tell *lslk* to avoid using kernel functions that would block. Some cautions apply.

First, using this option usually requires that your system supply alternate device numbers in place of the device numbers that *lslk* would normally obtain with the ***[lstat](https://linux.die.net/man/2/lstat)** (2)* and ***[stat](https://linux.die.net/man/2/stat)** (2)* kernel functions. See the **ALTERNATE DEVICE NUMBERS** section for more information on alternate device numbers.

Second, you can't specify the *names* of files you want *lslk* to locate locks for unless they're file system names. This is because *lslk* needs to know the device and inode numbers of files listed with *names* in the *lslk* options, and the **-b** option prevents *lslk* from obtaining them. Moreover, since *lslk* only has device numbers for the file systems that have alternates, its ability to locate locks on file systems depends completely on the availability and accuracy of the alternates. If no alternates are available, or if they're incorrect, *lslk* won't be able to locate locks on the named file systems.

Third, if the names of your file system directories that *lslk* obtains from your system's mount table are symbolic links, *lslk* won't be able to resolve the links. This is because the **-b** option causes *lslk* to avoid the kernel ***[readlink](https://linux.die.net/man/2/readlink)** (2)* function it uses to resolve symbolic links.

Finally, using the **-b** option causes *lslk* to issue warning messages when it needs to use the kernel functions that the **-b** option directs it to avoid. You can suppress these messages by specifying the **-w** option, but if you do, you won't see the alternate device numbers reported in the warning messages.

## Alternate Device Numbers

On some dialects, when *lslk* has to break a block because it can't get information about a mounted file system via the ***[lstat](https://linux.die.net/man/2/lstat)** (2)* and ***[stat](https://linux.die.net/man/2/stat)** (2)* kernel functions, or because you specified the **-b** option, *lslk* can obtain some of the information it needs - the device number and possibly the file system type - from the system mount table. When that is possible, *lslk* will report the device number it obtained. (You can suppress the report by specifying the **-w** option.)

You can assist this process if your mount table is supported with an */etc/mtab* or */etc/mnttab* file that contains an options field by adding a ''dev=xxxx'' field for mount points that do not have one in their options strings.

The ''xxxx'' portion of the field is the hexadecimal value of the file system's device number. (Consult the *st_dev* field of the output of the ***[lstat](https://linux.die.net/man/2/lstat)** (2)* and ***[stat](https://linux.die.net/man/2/stat)** (2)* functions for the appropriate values for your file systems.) Here's an example from a Solaris 2.5 */etc/mnttab* for a UFS file system:

```
... ufs suid,rw,dev=80001f ...
```

Some dialects that do not use an ASCII */etc/mtab* or */etc/mnttab* file for the mount table may still provide an alternative device number in their internal mount tables. This includes AIX, DEC OSF/1, Digital UNIX, and Tru64 UNIX. *Lslk* knows how to obtain the alternative device number for these dialects and uses it when its attempt to ***[lstat](https://linux.die.net/man/2/lstat)** (2)* or ***[stat](https://linux.die.net/man/2/stat)** (2)* the file system is blocked.

If you're not sure your dialect supplies alternate device numbers for file systems from its mount table, use this *lslk* incantation to see if it reports any alternate device numbers:

lslk -b

Look for standard error file warning messages that begin ''assuming "dev=xxxx" from ...''.

## Diagnostics

Errors are identified with messages on the standard error file.

*Lslk* returns a *one (1)* if an error was detected or if it couldn't list lock information for all the *names* that were specified.

## Examples

To list all locks, use:

lslk

To list locks from the host ''klaatu'' in the local domain, use:

lslk -i klaatu

To list locks from the hosts helios.cc.purdue.edu and vic1.cc.purdue.edu, use:

lslk -i helios.cc.purdue.edu -i vic1.cc.purdue.edu

To list locks held by processes 1234 and 56789, use:

lslk -p 1234,56789

To list all locks held by process 1234 on host klaatu, use:

lslk -p 1234 -a -i klaatu

## Permission

*Lslk* must have permission to access the system memory files - e.g., */dev/kmem* and */dev/mem* . Permission to do that is granted when the *lslk* process is run from a root shell, or when its ''setgid'' group matches the group (e.g., ''sys'') that can read the system memory files.

## Bugs

Perhaps it should be possible to specify the host on which a search target PID is located.

DEC OSF/1, Digital UNIX, and Tru64 UNIX *lslk* won't find locks applied with the ***[flock](https://linux.die.net/man/2/flock)** (2)* function. It will find locks applied with the ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* and ***[lockf](https://linux.die.net/man/3/lockf)** (3)* functions.

Linux *lslk* will not report locks held by NFS clients. It may have difficulty reporting locks held on dynamic inodes (e.g., for the Win-95 file system type, *smbfs* ).

Solaris
: *lslk* won't find locks held on local Veritas VxFS files by local or remote processes.

## Files

*/dev/kmem*
: kernel virtual memory device

*/dev/mem*
: physical memory device

## Authors

*Lslk* was written by Victor A. Abell <[abe@purdue.edu](mailto:abe@purdue.edu)> of the Purdue University Computing Center (PUCC).

Chris Eleveld <[chris@sector7.com](mailto:chris@sector7.com)> did the DEC OSF/1, Digital UNIX, Linux, and Tru64 UNIX ports.

## See Also

***[chmod](https://linux.die.net/man/1/chmod)** (1)* , ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* , ***fcntl** (5)* , ***flock** (3B)* , ***lockd** (1M)* , ***[lstat](https://linux.die.net/man/2/lstat)** (2)* , ***lockf** (3C)* , ***[readlink](https://linux.die.net/man/2/readlink)** (2)* , ***[stat](https://linux.die.net/man/2/stat)** (2)* .