---
title: "hfs(1): shell for manipulating HFS volumes - Linux man page"
source: "https://linux.die.net/man/1/hfs"
---

# hfs(1) - Linux man page

## Name

hfs - shell for manipulating HFS volumes

## Synopsis

hfs [ *hfs-path* [ *partition-no* ]]

## Description

**hfs** is an interactive command-oriented tool for manipulating HFS volumes. **hfs** is based on the Tcl interpreter, so basic Tcl constructs can be used in addition to the following commands:

**mount** path [partition-no]
: The specified UNIX path is opened as an HFS volume. If a partition number *n* is specified and the volume source is located on a partitioned medium, the *n* th discovered HFS partition will be mounted. The default *partition-no* is 1.

**umount** [path]
: The volume previously mounted from the specified path (or the current volume, if none specified) is unmounted.

**vol** path
: The volume previously mounted from the specified path is made current.

**info**
: General information about the currently mounted volume is displayed. This information is also displayed automatically when the volume is mounted.

**pwd**
: The full path to the current working HFS directory is displayed.

**cd** [hfs-path]
: The current working directory is changed to the given HFS path. If no path is given, the working directory is changed to the root of the volume.

**dir** [hfs-path]
: A directory listing of the specified HFS directory is displayed. If no path is given, the contents of the current working directory are shown.

**mkdir** hfs-path
: A new, empty directory is created with the specified path.

**rmdir** hfs-path
: The specified directory is removed. It must be empty.

**create** hfs-path [type [creator]]
: An empty file is created with the specified path. The Macintosh type and creator may be specified, or they will default to **TEXT** and **UNIX** , respectively.

**del** hfs-path
: Both forks of the specified file are deleted.

**stat** hfs-path
: Status information about the specified HFS path-identified entity is displayed.

**cat** hfs-path
: The data fork of the specified HFS file is displayed.

**copyin** unix-path [hfs-path [mode]]
: The specified UNIX file is copied to the named HFS destination path. Unless specified otherwise, the file will be copied into the current HFS working directory using a heuristically chosen mode. The *mode* may be one of: **macb** (MacBinary II), **binh** (BinHex), **text** , or **raw** .

**copyout** hfs-path [unix-path [mode]]
: The specified HFS file is copied into the named UNIX destination path. Unless specified otherwise, the file will be copied into the current UNIX working directory using a heuristically chosen mode. The modes are the same as for **copyin** .

**format** path [partition-no [volume-name]]
: The specified UNIX path is initialized as an empty HFS volume with the given name, and this volume is subsequently mounted. The default volume name is **Untitled** .

The shell is scriptable, however it should be understood that the above commands are actually implemented by Tcl procedures prefixed with the character "h", e.g. hmount, hcd, etc., in order to avoid name collisions with other Tcl utilities. The "h" may be omitted in interactive use for convenience.

## See Also

***[hfsutils](https://linux.die.net/man/1/hfsutils)** (1)* , ***[xhfs](https://linux.die.net/man/1/xhfs)** (1)*

## Bugs

**cat** can only display the data fork of a file. Text translations are performed unconditionally on the output. Furthermore, binary data cannot be handled properly from within Tcl scripts since the character with value 0 cannot be represented in Tcl strings. Use **copyout** to copy files without these limitations.

## Author

Robert Leslie <[rob@mars.org](mailto:rob@mars.org)>

## Referenced By

**[hfssh](https://linux.die.net/man/1/hfssh)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWpAnDV05ppP88N9k6hWnNJucj-IeZ38UrpKObigNMk16JJgtyraCv10Cox3tWhkCds7X1whKdO7Y-MZks7b_bRHdALgObS2BzBKBgFd_5wPosDWQjeuF--tCyCPWb0StRpdPrW8kQmo75aePYfImK7W7j-5GcKPuxF5dRdWZ923NzPiITttZ12dOzCHDnB4y5qfIRfBB2pkLRVhnZMHbQGvCgkRX99H_V1qyXVQrgzsxsdhS3Io2R3uU0f-nH-jpNajfzZm_idYPHT6QR7wtAUZD4WfhyLOWUqRgn2QfVncR9-V63sN4hKg1z7ENUcm0GbtLoGRkcLvAv94XFKrRMOBn6IsjJBxD1lnOHJUobd3P4Rg6zo7r-pawA6XIWU-G_lGMIXnbivJBQqnBQ0j630zG3wtXF2yOVfxwly_uNCKbmIEMYprZd4mj-RdPxYAif9TFI8Xd1sUnlhkayoceHGXCHBN1_OjkG2v6iWyEkoDz-WdWNJf5FjD5hCnTMrTIRnpIVhEScViiybeOT3dDqzdPLvPVmNLBRoyHNAbtRV3XgifL8tgwA2qsJuvIhZ8c1BmNxbKMUnLPUAznXur6p7IE4AXdGQlkpOAGxM1qoij_wnmBoLpJK7pTzstNZLdjmMwiTdzLM1SPpWevCOu1JfL5OFtZe5uMic5UyMwHEW6gjyGJz2RG3g6a7I2y8mJPOQnkIE6efKJ7WmROS4d3ynHnLQUNyg7xK_O1zCm40Cy1-6ffZrTy_qeE6bQfhIC7_e3YBuOd36T84gHbODDXiA6un1-uDQ0s-xqnxsXcsrbT_8IxkWbqotvCOVreADJHSmvD5NjPv76wOTxqp1MBBh8nD3wo0TKbFlyy1bGArCDx5sOfTDWd3BSTVwU0aK278eX0wquCoTvnic5lGhEknZdG9iFTRyflu6xJvcPX0MtCl80gHPlSc3Gy4GqoX7Udl_TMXGZxloVdM57WMkwLZEtAjzD14SJEV7ufjOUaF3lPD5--NKqAmf252CxBTGVavQmeHLtP56Y4s48F1dCY4tDr9d1eDsPmdlCGU9AD6N01RJt5EWaXtP649mZaIhOv_HLiImxWMpbr6jCKapSCOdN2Fk3bLh2Hf_tfq2rK5UaW2PbrJ_bFpzUNqXApDfiPFpPCCMdNgPwtY1vcM7CsXcTl_MitjKtqvPcjUOTlEZ9z-XR8YXkgaDPduzMH2c8XprbzUQbxGeMXeNxNCIXLnPilRQvZ_18Z4jsvqlhBT_oGUDucQ7xu7akW9_4gRQhfg5_THvdUhyCrESzABaCoOJp6iMlwW2TfEXdbPuLshOV76GInjA8GW6Q18WhEsKQkH72dnmpxTAAFZxoHaSyj7Z6m7XIvOSGMZoPQQ1d8vMBi_fZGd4OcdsqHVgRwZK4Wa4h1z0SRqMRNoeN7OrIgi5d5jMS_ztdec-gHCJQrGDym0RcjVQV8vR-jcV80BMfoBMSUjWYwVDPt1tYRBDllKLnSFFQscEVJ2lHhRnSS2gYE82WWcD8pTUmwF8tU74EP3tYsSsg2--WiCuGoSwapbsNqZ6yJdCA_cUI2VneTft65kETYq-IchXMYJCeCS29dHwkqJ6AabI0YvxJM1Wh_YHOwKfeU822sgQbGKp-UIpEt73JFpUWWfNLgKKJMd8-GDtpHFHpfeNKbzPJxzHKuFMw2M7bmsnfc7myqGXf4UoRpAP9hIOFGtlQB2cqD_RB0rHVc3F9aE0oyaEgPpi7l8bze866LwOxfeViD-3SkFjkHJKeYHUMgnisBjiIZu66DvJAfAKOYvociKoxT-eJvjhwqXy18j4Daey0-a1gVUpqrWhbn4kEAeH7YVU14_zgm_9t0FF8pX7EY_7zg04JsMDsOX2YHrbF8q6632YT0ByI3lofEgtaiUbeonyZJM3AE7cBUtjO_W2feo0338RC98ZF6Z1LggPRzPxYXJu2Dp7q8Jb7ZaDqK40PUrYiM55QTNFYe6X5EkWXKT4wRzMan1M3Xdz29jTHk_jEebAxetUkhB4AchM120smVaVsjLqKK4yaOHAtV3AN0QCICGPHABqrwEcgku6R8wQyvuHs5LaPMx8IV05ZQUVkjqZld3qcj_6Ot4eQ9lFB0W89ymndL1vH1GP_lRW58O70J_4YHB_1um4AsQKhhLZBjm_BMiC0z__MTG0zFSjhFkdn9eBJcZGw0BHUzzhcVqyAoWZX3flQSSvqfJzI9oX4QudbYqq3_6DaDlcs-jmeW37fyJd-oSgg0BbIw6oo6p416ilUmfeg56PYPXlEUfh5pKRX6EMwjeQZVoivwOXA7O4Rdyg2TaPnOKboPjBYHvfSz0Tjnzaqav1RZu0GkJlAUS9UV2Cy-8aFdQ-LM8uCu6mR6mpe06uN6ncRpX2cCrL98dfCPYQAWCXiQ4MR_EwYxyNWpnPk1xQPdsabKTUGDiXPgllQKn9RvfFwYZ6LWq6fIV8q4fEXohjkObCUMPvuZLCPGioCQftg_Al-PW-j9iIx-oxPbzRnytLbK5OLZfx_mv5uhHVe88_XUgQvF0&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQSq2qFaID-LiHJcMJG5kQz7UISl09YKzop_bXrxwHivZKR4-yQ9SviO8cmIFThgDZMW-EngCj0PIRtsyd4D7u6OB8V9A)