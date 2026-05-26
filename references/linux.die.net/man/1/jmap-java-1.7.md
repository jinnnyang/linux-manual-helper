---
title: "jmap-java-1.7.0-openjdk(1): Memory Map - Linux man page"
source: "https://linux.die.net/man/1/jmap-java-1.7.0-openjdk"
---

# jmap-java-1.7.0-openjdk(1) - Linux man page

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
: process id for which the memory map is to be printed. The process must be a Java process. To get a list of Java processes running on a machine, **jps** (1) may be used.

executable
: Java executable from which the core dump was produced.

core
: core file for which the memory map is to be printed.

remote-hostname-or-IP
: remote debug server's (see **jsadebugd** (1)) hostname or IP address.

server-id
: optional unique id, if multiple debug servers are running on the same remote host.

## Description

**jmap** prints shared object memory maps or heap memory details of a given process or core file or a remote debug server. If the given process is running on a 64-bit VM, you may need to specify the *-J-d64* option, e.g.:

```
jmap -J-d64 -heap pid
```

**NOTE: This utility is unsupported and may or may not be available in future versions of the JDK. In Windows Systems where dbgeng.dll is not present, 'Debugging Tools For Windows' needs to be installed to have these tools working. Also, *PATH* environment variable should contain the location of *jvm.dll* used by the target process or the location from which the Crash Dump file was produced.**

**For example, *set PATH=<jdk>\jre\bin\client;%PATH%***

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DoX_EBQUSgduGWCo1oqGP-z6KhcLfumkRHZnz-PaWK5FHt2YRzdSe8DnFhO4kvRrR-k3EG69dSh_dseRNu82sSSEpHb4OfKb9ykeEn4O6hYDILQek)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssNkc6WVo7ZDgg-UAtwQYK7ucBRn2V4Qv3mgcbbZ7gN_KGeOxpSo87anpR2oRD651DdJaX2fWs0B5JyX7VYO1h4ZhixCo9g1kdqP5FWrKDlO2A1ZmV1ML1R9iJPVXc3u5lA9RXdH-3rrELWKNHjbjPWsdPmj6ZNtSuQZCw52C1VC83orAoAo19EToQtiOmFkwdE0gpbpBdmQRfvNSAJz76wclgRNn1LOPRMdVikJHKZOmhLgGRkV845aoLdr50L5DETBFLIrGBPRJU7i3zdn3oMLiSg0oOM90p3iu4FmSJou269TAccBtuteiB15MCYCfS3j-ByrvjtpRnbjfjdMq9durd-fiTeZ-sZ4n0lrO3QDijMJ3nTbHBYlndK3wjstUs6nfvxIgWw2F--iS-JIcQLN3f5BfTvDjWDgSYTXvRqy9UfkV3RGYDg4l5oceQ_l8gMdYpmzwlKnJck0DGFsJYBFzGsyUlNuv6sX0A8hThdg-Vvg2jrbJ4sZwkwtO46NCzXyskfZUdoqo7Chjc1rzU4A3LRpmgwoQEA4Q-zSiGvRgg_4OEIBygONmcea0Gy0I6bNWglzJX_DlxU1ZONlUmOvdq0g3GztQt7LiJOvnYlT9IVumkVm3YZm7ajihoZzTL6roHQtUb3yJcbFI_zHyJoroRusU9rMng2arxXq1dLbucFGTcblINmIbD4cWGPcQMmH6X3uqpMhiKkHmSlboY0K6OEDRCjDcojxFRgsNzF7gzf1CFyC76UJ3CNIPqlZ6Rk4r_y51nUwe8ymVs6ReNiLqFdEoq2NfbAZDVGOcXeUw_E7FD9JVGGH3nEHlB_Wn81zo_cEdhP2f3QOwrEf7eXAdKAM6z4zHuOBTX9_Nk3FRCFbY86U37jZxr4dtNPDNohdIulBmG3tTFZikbB-w1sxld-VBA5m9EnebVPAh1uyjetq8ZqlkO84BLwOKygOI_qRZPj_xjWdkCPWOl7kt_t5-9M-ymTjxivqTNZwqtLIm8fmAdyryVcyxuOdn2HBsKw0u_1l8xCeyLAavke2RZUGU9ryNMaWRDCpWAMaFeKiCCpdTUouca8jKk1tVzBbAgCSNBH_lNYqd0U0dfncgWMwo3uOwwH5ZvR9idggdISmSY_pPv96WeE_f9uGSjGZzwQAyqpjyYSaRmidkoWtexAl385hBPQ60XmCCHI5DwTKZV2sD2TH7K1DMTm-wIG2eLGMaBovdGMMvtYbhqRTAkZkF1nVEgGULhvGiTKhjvfmLX82kQummeizjubgw-ESNySeliQ3DxhV_T9xu5_wHii8lJy-Z16tIrHY7sNQWFWmATmaWR81_QKquRl1euODhfTX5lNOCc4cQL-SOwQK8QMAiRL3c3HQVxMETTiorXHiZo72SoxXq-EJWYm6zbcOZ5Ls3QrW2QDGeak7Kcb8GK7uIUX5Rjusz9BhMgP-L70RoJM0fRoDpKqYvu-UXrwQmO7lN7QzRWigOLzRw0mRWoAPvVYxBXYQFB92PpeYEoKbipjCoks83FPyM2veNhf7gQAWo6nzhwKn2GXffHoK5QMvlwK5h-Kho6EgpriMNa_3hnEFlUItHO8sDMEmF99_4aUbXJ-2ul2e2Mkqjrm2Zr0Wl2Evj7IfcOL8lj_MjRTuGgbeighMw&sai=AMfl-YT-RWLqO33Vrr293h2M_GuWwnZSYWe-JBNEDUqv6l80xG6llHqgOG0PE-O_fJDM1A6xNrSkJSqxshdv3MIoCGvymHCUS0Ta8cUKCAdDzA6S4U2vd-WULqPIX1a1sOlABVEMnzp1PcOIwakvcq1x4ZlgSQwYWCNVEB6ujRnXhCPbu1sx90HxgbIAaE66jOrK0ztNsIGhk4tI2rywKVpIDE1kYGQ1d5H5eozZnGoii-7F7SUnIT-PcB6A-RqXK-ro1RiN6GUXhPWTStMTCFwLj-f3FSggBInY2NScfTfVkqQ9VG5RscpgqeeRF7sluitGeUdKlQDQbSm41fiPFTjAEazdTENNC5fT3QgNDL2JEPIPCNArmCWfPpEuAzMiYMGLJRRuEiOu0asdQtQaXmzd_Vuga5DS8AOlcwfCZhyqujPv-6-sduOchfsXydcmzEAUjk0c8rQMS12uA-dhBgHBC9AXViP-bNzYSA78M0JBYtAW1rEdDMfRSZbpjJKSiNn-RRJ818NbHi8EXFithCnIF8Ln5Wx6TJ7LjtHtamkbtMKjuVditPLnwLJfFw7a6LY41LGCcXlECFC7IdUzW426Nahp2V0svVqY4Cy17DCXF_Kzp8rlCgPSRMSS4aRhpU_JLVQj_yDY0a8lJ7mu-jz8ANWj3D9aexA9cIpgfhoMATmT9Mt3fW0Uxk0pZRpP2O4NI_tqm3XjW88SFB1aNa79DgjP7R9wW47PMUjj4pAnmPWu7GX9fh8xPil_FGCSX4DDtDuw63zq-nci5oUESJGaUJPl8-aOLoEozMzVfneUSdwdSE6mJJFIzBuu_oiM84in-z25a1iYAxw9RQ&sig=Cg0ArKJSzCuIt8iG_K5o&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWVQK3YvSQIV8dB90K6PgTWGY0pKD3fegpIJPkKs7ld-WvEKTZadOCb5QNAQZKgQhvyjLy0IPb3pKCxW3oaWtOYbei_rAyxg4V5zsjrjRROtaeJoKQaPiaHD4keRJIBk2eXAe20QECGxyN3e14g4vJ0gfF_nP6N-wlaNuAsBHC1JQyd9VKscuI7p0CadeqsqVNsTy4nYdnF2VZPKLoxCd81abspTgDYppQBfPK0Sp6S2DrM8ls_cy9_VRf8UHbFrsplXSisvVkPikyJIK54cJ1-oovByMSDVuM4LuOIMJQxNolrhItlnjLYe975JEYmn9MEVd57rel9OIeNtM0v2zpMbTY9vDrgtUPDTtW6wkHaDmUb9PuM8ngC_IF5wKxVT06LQDPSyPwX6jr8uUdqGKJ9fwlWT7v6em5Kxq5haG9DB0shfyr-ZwjgDXoCrnONqPgVL2L3W6klgfHMwUmLCUnW6BpMlKv0xatFBxY17Z1X7hRONebruuYYvyeB4NpZDUOB7gr8G3qhv6_wGFPOxaXTrHSBt8PQYEpnxzIAr1uZZxQPZMn430pqOKcBTakhva8qfZh0TWgTUqyW-LQRsB5P57pjUuA2v90DxTvPcwx1WO3a5jwdhhyM5bQ706Uw7St_xbHAUFI1BlKhrHHjooHqbsp6v_jgepHT4y7B3XCogecshthats3a9XkQ6HyM61TwNGQ8j2EGSn1KUEElpVvFzzmbqnFvAMEWipDcFyKYMVz7XgyxYiP5dnLxpuZVigFrQDmfrVhx3nVD_jkMymngZBz54F5fh1g2v5KNNqxOPp6wZbdkljusGJPr1TStWt4ILO3boeoclpHbWxNHGiE42Vx9JA1v1mQ74AryQ5Gnvx0sHkC4V0eLftrqWIzJ7JWO0QxgLyMH76dAJhfnOx_XeOrTMEJqvlxoUQLwy263rVi1dggcM_3Ojbs6gMdqSDqK8QNVTi-9ZegjXcgmdlGpVx2pKLLgEvflD50Hmer9HIxHHKkeHSJuSEKnEI-8emZREwgdQCuBg0A3ubGgOxOOSRjp5SGxZK8t1egIQkaP4QPDLlAQfoEng32ojS79UESqvRMX4Azo2GQ4e-hstp0OXsCNmZM64MP8MC9Iql35HoTCSwnXloDqlv48sXGrOHy6g_8YlUnoLarSy9iAyu8aujD4AIE2DClTTzUGXXUg-jIgEXJgq1wGtPP_jOa3sVzjS8IazmMqHvdCSZbb4JMPISw_M00VBHrgS3H932LFGN6xmZyoW7uNs-3ZIzyXwpVsP5NaSk8rrwL388s2PFTy16TW1pbUxxBuuxLxVny5m6_ebaajfNsk2-TBaUCa7MaWStjS3_BJyvanVcDd2wfWHfwVp0RayidB8OeT_4qv3rEXSncVdKbLCaFS8YGKp5an8EZgBMLY1Y9lMhG1OS9opMv2oIrid76vrxgLKio1qFEZ2Ohyd6V71U4i2uayDz2IMoj1Uy-7aI3SwkYVBwvOy2rpXGd6Rdj_Hoi1MB176YQ7r5RDdUvoVQdSym4HA8XE56wEPrYm6O1DAZm2-tX_R7vXuHt4VyB3N1OHEHMXgE9oG5EmJQT5l-Hq32HhQiTKqwdzOoOse6J-30gzchYxmzTWAqK9uLbK3pdAWAmjfDjNbVTR92jf1lPfwZYfrtWGp94ZCpJBy5aeGMqrEuOV94w9x18B0wlxd3bq1w6qsx-frZvi2Kr7qiSixoNnrDB2vju5qzWjCBQoIEGlspvHgZsdcE_rvfwrPAKgJhOR-6uWpPGFX1OuVlW9mBd8bBxwWm6xEBtoRg_dPoV_atr_EnHF38CSSWxWRL9nsk6zm5B2aCFVN_fXOOoW2NZgw1vIpx36UMwnUz3Y3lpklp26HQa0F7dndzzxLCmQVOxHObikBiZnLqEVZOBNfJY9hmiZdIP1txf7fc6oyLk3Ql1_rAVOI4t_R_zRNt0ZPTMqVj_dAti6tt6hVp8056ghk1sHFBJ6QIIpT3wRfLZ4j3QvycPvWAOv5q27tWRkSZ_dgvrbirFlM2Im5zBIv7rQjPs6vp9mXitbBlxFqPklYVfrbjoykZXOXjVUackzTy2_oxtBWcDOXPXwY7u1cXnOyuy9zbvuR0UKObvvg-SzNCMwDTcDw8bcw6w3Ma6Y9gzaqX9Odgp_5CS1pHnyp98gtUSyY8Y234u2GAwzjVoYDsSUUQ-WWQ6Sg_LLI2EdtlCjJ7NmAVLUvaS8woFX8eVvl3h4h7X5quZ7fGFt4zfWdrSPGb2-LWF47xLwYuCPIRyFh8KxULcLMkkMNLV-qY-FZfsGxUe3VQyP68Q2PFIaSN-QmO5xnrPjs8C48libCOKFQaa9ro-5nX5IKBf-)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQOQKdv3Bqnv2_04Sv276I5gDy7Kvi6rdLdC5ZKZOiN_CfxDgfxKVrXjMT7MK4hdGm9s6M0-3WMmqOj98LuPHcOh3EhQA)

<no option>

: When no option is used jmap prints shared object mappings. For each shared object loaded in the target VM, start address, the size of the mapping, and the full path of the shared object file are printed. This is similar to the Solaris **pmap** utility.

-dump:[live,]format=b,file=<filename>
: Dumps the Java heap in hprof binary format to filename. The *live* suboption is optional. If specified, only the live objects in the heap are dumped. To browse the heap dump, you can use **jhat** (1) (Java Heap Analysis Tool) to read the generated file.

-finalizerinfo
: Prints information on objects awaiting finalization.

-heap
: Prints a heap summary. GC algorithm used, heap configuration and generation wise heap usage are printed.

-histo[:live]
: Prints a histogram of the heap. For each Java class, number of objects, memory size in bytes, and fully qualified class names are printed. VM internal class names are printed with '*' prefix. If the *live* suboption is specified, only live objects are counted.

-permstat
: Prints class loader wise statistics of permanent generation of Java heap. For each class loader, its name, liveness, address, parent class loader, and the number and size of classes it has loaded are printed. In addition, the number and size of interned Strings are printed.
: 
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
  o
  
  **[pmap](https://linux.die.net/man/1/pmap)** (1)
  
  o
  
  **jhat** (1)
  
  o
  
  **jps** (1)
  
  o
  
  **jsadebugd** (1)