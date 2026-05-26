---
title: "jmap-java-1.6.0-openjdk(1): Memory Map - Linux man page"
source: "https://linux.die.net/man/1/jmap-java-1.6.0-openjdk"
---

# jmap-java-1.6.0-openjdk(1) - Linux man page

## Name

jmap - Memory Map

## Synopsis

```
jmap  [ option ] pid
 jmap  [ option ] executable core
 jmap  [ option ] [server-id@]remote-hostname-or-IP
```

## Parameters

option

: Options are mutually exclusive. Option, if used, should follow immediately after the command name.

pid
: process id for which the memory map is to be printed. The process must be a Java process. To get a list of Java processes running on a machine, jps may be used.

executable
: Java executable from which the core dump was produced.

core
: core file for which the memory map is to be printed.

remote-hostname-or-IP
: remote debug server's (see jsadebugd) hostname or IP address.

server-id
: optional unique id, if multiple debug servers are running on the same remote host.

## Description

**jmap** prints shared object memory maps or heap memory details of a given process or core file or a remote debug server. If the given process is running on a 64-bit VM, you may need to specify the *-J-d64* option, e.g.:

```
jmap -J-d64 -heap pid
```
**NOTE - This utility is unsupported and may or may not be available in future versions of the JDK.**

The only forms of jmap available on the Windows platform are
jmap -dump:< *dump-options* > pid
and
jmap -histo[:live] pid

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-Az1sxwRvdKqIwBoPL1Ri3mSbgeZkEWoRM0_RgdgZWRNa9lrW05u5WCJT0Bxku0FYXDgAFkqg6993kav30aINlN9rnVszEQxfIbOsNm6mY4EuvZSmg)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvQs25vYQ2NpfkUoe_W7ht4evPJAbSL6C4tikrg0kyXlvwdPpqZgxSqQZeDLxqa_wYlsNwR4NE3GZM32xA5pYaySR3pkHgKvHlpRAwBR0yiM6sWZX55_2fxsev-gdpwWPISCuTRwJ_VANWfSlUwmaCrhvuvgU6DbWvUVDVmUABMt4cUW0-OyRelQaDUw7logdkrtfInuF7IOw42N27NsZjmaG1WI-COHSnV-AO4WOk_IoGIRUmW-Kqg1Xx8lMtdvtpS8EZPEikZ_89SSrB-WETB0YmwGv2Yc8HzW3peCP2Xc2DfpCq1p7t8KXS0nuLfBWDDBSXgGqxTcUTF_Y4tWadDH5H1UddTOXB0gRVKBAe_j-RiRmecF1BnZQ_UV_PdMUd0CukaUY1B8j3phhmTFSXFIpNrlNBIDcNJYaGB9297f80QVWgAyiQV3asMzcOuAFKsa1E_oxpKnJIrPILNWkfEzdzz8ljzT9zmbsOtz3jNXZDnWcMsiv4IaYSHJyUuhn8vEAmoqOJ4MdzLHRG_enh5Fh3PztvjkyuiYz1zhRPKPzHuFX7ctn5YQIWnyhgCS_4JUDlQEPjmiAkonFhyROL-A-jDXZpabJCZgkHlUuq_Fz44kwNbO6dIs2hIQCrmgxqZXBsXgI4fSz-ud52p87ZG7ZUuzBzsW0386QbKRxhK8ucUaBxNmULm7uUBwwDWUvYe8PxRR1AC__8aiJQw-GaJm8RLVxoojLp1FJFiKcScLjv03LjQk_ial3FWzFngUDP8K5TiyB-rJIphCJToUcsg6D6osv4V0nQ231rIzc1bfvjw8ZSIrhKopd4YHFxbuWipH8vJHIwC-RAS4VZJ56-J7LIhA9LBJK5P2blb32PrrA4fYt37LD88o6zOU8NrwhM8zxkqVUCkKQ7-B1pcatGE8TZVoAm3I2qbe5twjtsMJGbQ9nD866lfk_H0JxK7cXuGzqZNa1qyC8km_FWP4BeQMvv1GhzRbHKlg4vlY6Yvgy9ucRFbTys255nZJ_G19UoQkaOQxG2NJy4LiRjBK8rK_ecavlFOm52UhIAn3jijGTq7ZjKAJzeroXQCbgwa_Lr5tmatnaw3xqKEVqH79qcz6YBNgpwP2eOgItndsKrIn5CSAPDBUQ9cpUoT--yT-cHFfzzWvx5W-UHAnzOqI980cQEkJrZ-k5IXLeJVxPT4VUG9AGIoQCNSjDJNP2BzIWJaANfvK4Y3y67nWbqEbjgheJ8PRlIFPdFVLKcCP22jbqEs6RXlpJS-t0Dw93Y_RxAt6jSgCdGiDcDkgnwi4mhjZcLconF7MJPiEMGIRvL7ujlHKRsDnKms7f0pLDbcq57Sx_5tU8Pp7mfSUI50qgaLsMSYFCxN2kcpUxS_qx-zK8zDKK67w29IVw4ggkff-o9w6apDu6taUrpoObsK_aKKY7eV2oO2mloDpi1g0S-_p_x64mr41vo5y_0HzHa8UGMwauZKM4i40zDzOxUYTJWHKDfhjCp78yGvCIOQ9Pse3sS0LP3L_P9gzK-mm4fT4IGlwNHY61JVSBNhvbgq7CiZqCZUkyB8xKpaIfJ1RSuekOEYwqTLcZrUbi-2YRC4CmQDDR_CET7VXsvg48arcElA4xbh8ES8l9JtCqXXLkpnYJH_c7w7WINB5UUr35yNGhReC7Cf0n9Z1-Rg-v79jQtw0p9UorEY0RU28Jyrm8kAbNxaCHT4jI57v4VvNtMYd1_kOwjzaMJ3QPZPXLA&sai=AMfl-YTq_-am40fv_6U4WcUo4ZeVJXpeLRvXCwFOHV4LEHJ4Nv2GDO--LM0Jzcete5W6sdwIdqUiNXA9ngdOynX73bqaQY3AhzclRkFBA5oZOTngXu_dQ2tno6u4ZgT89SPhZYzQ7bMKZjWWFIFj-JgCUM3qpd_1oWxD_w8GySy6xjV7JHeQMaLYz5Wr_TqhdVQZZASJ-_ihPVTWzGrSmA-R_zsPOqEM3fFw_3B4biOLjO7smyHlXGrf4DfdHvSN07VVnlDdZ5cxMbCkLve62mwJA6bde7cNswRMYOhuBP7knGVv9qdno40KkGl2vPGDk3VdbYzxLo--14MNTm-uonemEwVch_RSndIMvAGkLUeUwCxbxBq1LR_ucMIysuu_7gV_0WtXV08m6_QuNMRf0_U_4YPrmwBh4X2ebRWX_m7w4VlE3CgD5EMAkJjLtIgx4iUsYPEg3SzwNSLFs2gNqnxn6wZVlsPatUb2GbGZyi8fO5mJUaMsfk7ewBe2PZJIbTZwrNfEEuetx5P18kWnBeOlfAxtfX5Qxjur2Mz0QZ9D5vFrCxwwW0mx0VKN94BwZ8EClcNMWpIExhuj0kT3_DyNiRsybGnZMyaLaACYRXCzk_WhcA8114MDXXVmcoUomvQSv0A1EYm3sbHn5xUI7qP-noacXwK1l2-Vge5a9IgUT2mArmAnJJ40LAQR7ryS5Rc5KB201_z585IRtCwJdlkhmwReJVNGmHc5KLsvd2SwjV3sc-UNcIzZzGQ_aoTARYRtqhOjT2HLr2EgRfhdIr1G-52lL18iwy0xNlkeeqjBHufhl0kIcpdCkMd3fsixdiFR1R2787qUkidLrg&sig=Cg0ArKJSzPd4EiSlGpLd&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXE-M4HVYi3Zo_Bpqb1EDIZd0FfH8pjSTqFQ9fcMI2rODSrVSFWZeGI18IPPsDrqJIiHMStDgXAbVq0J2E8hTk2etsXPmbA3yKYeEGy2kNkVfSUgp6BJwyAKdOZCX3nvDMWBTawYpClAk140eBT5oddUTMRTrJDOHeGKd9krLMPXTER_36lsdRrHw4VncM9WHD6e8Vl4SpsWMx4_NcgJr-YfjTIcFSnuB-9Nk0MWgE0s95eYDy-DMqPNO_hBmV5D8gTBgU66xvUKcdLpuz4txyOlEdG0Mf6ao3zI-TZ0w8lcE-x7o00l4Bx0lbReNcpiSH9E9akppdTycvhJH2ZoHW3CIBDIsiLNBIGQflR9coTyBw9WuHMKCMNSuTGsih_9wsqXrOELZW7vMRjnPdY7ZNHBcjNY6yy9lJQieNDDE6bRX_1xKjPCJVOBgmpWDPaZx9MfimApB6BRIGhKkeRityuvFlRcOmSGMTEwJN6R80WamzYEJh5qJ1TYPBuU10883pNNysVJQu_gnyam17MyatErsH4DgojAcahSQemH4T4Lqhzx8mVOJSnv6E1SS4lUb_qJRoQ_ecyRXL7oxF20LRUXgJNtyJ6CJN4swiW1YEzYRYlHNlZU0ziPxdDCJquthfG_Nwh2ox1vQ5-RR_2l9y4yZf9_2SC0hCR74GxoeUuUOeUdwYTq4-4DAK2GYoNV7999MY7LWEcyZv0JNdkOHyyOGc5zJEHw9zTr-Ql_rWPiS90ZVC_Da7FouHIlBpT_BX4VrDu04-OU2xusLjvIvxPUmYO4Ft0rZwqPCDxqEY0KDQiC7C3MfWVDjOicxPPbfRZTNIVmsdW4E85xFSdDuEk424pnbR1hoBLY8QVEl_hVQgKO3kNEYRPTfGfhItSbMpqzdvE6NjEoc9QIbC7RTviO3SKPRHor_u73BapYUvvGGRhJz0JTsm5iwpO1w45zM3xAft0ac62NroyIcp-UwRpi2zzv5eIXJgo3RLCpPnBa0lGaFlYHIU92JaU2C6n4W0ic15zysS2gam39tsfbDmwTjXYyoEXqxoZSDsJQfDgMQwHEn9sV0UeV_rM9TMy_XVdFO7STiKvu4SVuDrhVxgvA_xtEuJcE2IKt0U5JFWn4yb7B1bZndynYIQrUWIgBXJYt6zHIT70ua4LsxQj1W3qn6mgcbJERe-jqyjhU_nq9Q9N-ZdOaPFKJXzGyoDkjA4K-PSzQTgcPs4tXmAbPTM-tMjoVswvg2eshza2lVn5MyWACbvDYp58222u0S3GP_Omjh3G_jzHiAI28ASbuq32P-f6moXqKhKPGVTNhcyct0ng2X1Oj6MT7XLjPYJXyLTvx-jWZPMhDLZLX_I9TEWtShlio_XNChvzTbOyG_GTiJLBq0H1GxtzsGY5FvWJN7bZJXb-wdJVQPronB0Ri5SzwaRis5hORp5dE_hM1sqXGzD6x9_f4htrZ6JjXt6CzQIHUh_J_Ow0qBJo9TZI0odYU4V6zZaOGkydCZ8mPbGz_lCk-_ZejFuz21K-1I4Tx0fyGuGnrZihjkvGvhPi2wdaxqHyy7NjOSWJnAGRdekIl5r7BLzp0zFINRTFYi3thCOJJ-8IXH1l8Uyna3iyH_BwJjJ-i4vQFJpd6aPxtsF884-mY1V9DyRFEGVpiGv8xC46WmFt5dIRz53ziXF58Yz2uSrnCMqkD03wMyfPDbioiVTX5tUGmGd7MSplytdaaITQjIOkAoP9Vdpwu7MYLpE8rRPaSEEmx0Llrothyx1uYUYJXyVDIMeYn1JvgUoGSCXIrOsTYkBjSDfsKPi5zzcHKGG86DLrx6Hcqcn_Dd3pCXTf-KKUmiurJST7j88VlnkKzw250Pg7AEA6z8PvHlv69f0iG_KDCXKvjMqd_3PRwF7yd5c5AIEIbp3m-PCfQ3Z_t8x8pMuk7hnsSGRtimQha0KFoQsEmh-DX3NqB4rNjWkVOtnXbiWq16tzIiiI7lUfn_9DPVWEmzR8B9YpNTMeDCG7PE86KjihlZ8ZXb5yRqggOdqwHjC70ZeynKIdO-dhS0y64HXncKbinSyHFJVqOW4IO1Rx-Z5coveGj2XD0Xje0Jo-HIxQeLHknAJ1l9UtzLluXX_-Jq3jiT9X9gdynx20qzYu2L31uTdjhyXUFB9P_OTrwcflnZSRMdryZLuIfxfel44MfirFtt_rj7xGJ74kXBPRt6JBelrIOlpA0ksx7lQOBStShMMDIHegUxtSdWjEjsmsrh_fUoOP0nS3Qc7CeEtd46opL4u9vggKzlsDkI_X79kVmiZ5BgfRkgkb0O5hdr6KVX7sL7XLS0l1-or4Ae1q51DMkQgIip3dEHXcuB-yFvShW_PJZfNs66VvJVDVA6tVw55tX5JMP0b2-69hztNs9RNwXQjgFWvgzGV-EHeX8TdxHR8nX1n0634x62HHxfW6HiId985zWDsFKA)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTmXuOB8Ig6hwp_fOMI5kRpeCbif_khbj73ZX-tcU9G_QMG4DzsSVjyz_KfBAWbcgZJR5JumCAjmzO7NqRfIunSRIV6oQ)

<no

: option> When no option is used jmap prints shared object mappings. For each shared object loaded in the target VM, start address, the size of the mapping, and the full path of the shared object file are printed. This is similar to the Solaris **pmap** utility.

-dump:[live,]format=b,file=<filename>
: Dumps the Java heap in hprof binary format to filename. The *live* suboption is optional. If specified, only the live objects in the heap are dumped. To browse the heap dump, you can use jhat (Java Heap Analysis Tool) to read the generated file.

-finalizerinfo
: Prints information on objects awaiting finalization.

-heap
: Prints a heap summary. GC algorithm used, heap configuration and generation wise heap usage are printed.

-histo[:live]
: Prints a histogram of the heap. For each Java class, number of objects, memory size in bytes, and fully qualified class names are printed. VM internal class names are printed with '*' prefix. If the *live* suboption is specified, only live objects are counted.

-permstat
: Prints class loader wise statistics of permanent generation of Java heap. For each class loader, its name, liveness, address, parent class loader, and the number and size of classes it has loaded are printed. In addition, the number and size of interned Strings are printed.

-F

Force. Use with jmap -dump or jmap -histo option if the pid does not respond. The *live* suboption is not supported in this mode.

-h

Prints a help message.
-help
: Prints a help message.

-J<flag>
: Passes <flag> to the Java virtual machine on which jmap is run.

## See Also

: 
  *
  
  pmap (1)
  
  *
  
  jhat
  
  *
  
  jps
  
  *
  
  jsadebugd