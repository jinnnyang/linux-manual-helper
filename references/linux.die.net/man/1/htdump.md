---
title: htdump(1) - Linux man page
source: "https://linux.die.net/man/1/htdump"
---

# htdump(1) - Linux man page

## Name

htdump - write out an ASCII-text version of the document database

## Synopsis

**htdump** *[options]*

## Description

Htdump writes out an ASCII-text version of the document database in the same form as the -t option of htdig.

## Options

**-a**
: Use alternate work files. Tells htdump to append *.work* to database files, allowing it to operate on a second set of databases.

**-c *configfile***
: Use the specified *configfile* instead of the default.

**-v**
: Verbose mode. This doesn't have much effect.

## File Formats

**Document Database**
: Each line in the file starts with the document id followed by a list of *fieldname* : *value* separated by tabs. The fields always appear in the order listed below:

**u**
: URL

**t**
: Title

**a**
: State (0 = normal, 1 = not found, 2 = not indexed, 3 = obsolete)

**m**
: Last modification time as reported by the server

**s**
: Size in bytes

**H**
: Excerpt

**h**
: Meta description

**l**
: Time of last retrieval

**L**
: Count of the links in the document (outgoing links)

**b**
: Count of the links to the document (incoming links or backlinks)

**c**
: HopCount of this document

**g**
: Signature of the document used for duplicate-detection

**e**
: E-mail address to use for a notification message from htnotify

**n**
: Date to send out a notification e-mail message

**S**
: Subject for a notification e-mail message

**d**
: The text of links pointing to this document. (e.g. <a href="docURL">description</a>)

**A**
: Anchors in the document (i.e. <A NAME=...)

**Word Database**
: While htdump and htload don't deal with the word database directly, it's worth mentioning it here because you need to deal with it when copying the ASCII databases from one system to another. The initial word database produced by htdig is already in ASCII format, and a binary version of it is produced by htmerge, for use by htsearch. So, when you copy over the ASCII version of the document database produced by htdump, you need to copy over the wordlist as well, then run htload to make the binary document database on the target system, followed by running htmerge to make the word index.

Each line in the word list file starts with the word
: followed by a list of *fieldname* : *value* separated by tabs. The fields always appear in the order listed below, with the last two being optional:

**i**
: Document ID

**l**
: Location of word in document (1 to 1000)

**w**
: Weight of word based on scoring factors

**c**
: Count of word's appearances in document, if more than 1

**a**
: Anchor number if word occurred after a named anchor

## Files

**/etc/htdig/htdig.conf**
: The default configuration file.

**/var/lib/htdig/db.docs**
: The default ASCII document database file.

**/var/lib/htdig/db.wordlist**
: The default ASCII word database file.

## See Also

Please refer to the HTML pages (in the htdig-doc package) **/usr/share/doc/htdig-doc/html/index.html** and the manual pages ***[htdig](https://linux.die.net/man/1/htdig)** (1)* , and ***[htload](https://linux.die.net/man/1/htload)** (1)* for a detailed description of ht://Dig and its commands.

## Author

This manual page was written by Stijn de Bekker, based on the HTML documentation of ht://Dig. [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWhEJDNS4lSrAQRVPv1782_I0NUujBJCs760G_pm3XhXTOmdVwfsTfRSmQEtDUB3KBiZNcPfl6qdKlLBksQffVDl8Y-LfifAYBO2aLt_tGCZYTgEpd_ti9UafQdCdhuOjb6NKNHSbXMmmqWe4WpsSheNrW65QmO3ntvoIg28XK2HprgBhvT0DXKTgkKSDbRHCYpN-l-fqo_a4VQ0x_r6wM5atHm1hEgKLcVIrBWMMpjgaiiSPf2NKHw5Xh_eyHLc592GKJaBpRgds1VdLARSRBn76YkRwlRzVuIXKkPmFGIi3eAVgMWvXFVzJjeX9bzv8THKEROBrtWeC3hUMj3MFp3-8AYRjmGNywjAv2DcRy4TuNvlcSXq9fkbl9KCizNqqUTjOlh3yNEDGSaPDkcpJZCS8YfsDHafjznbXB6XhAL1gzncj5EJvPckp2guouzcaSSXBCcor3hoXEltKID44srx-xdoYYw5vAL1HmxGtrR9n9QJg7E6E403fOdLqHnIri8Wpqz6zegUS59u0cnt72GUiKFH1apLAofxB6KvWoI1hfxJpextHK4Wt885WeVY0B0k1LugzUU1RleMRv4mxjBy9cz-NBB9AgcBoRFS2hF-kiu3JyiHPEsXqhc9oRBQsCJs603X4gEhD3FjwtRovCduiNi7sBCmOzNkSrtPizvxqn8jI9kmaIaaHub_Zu5dwsa-AOm_l6EoPdLbLH1k-ez7HqncDuCmQ2uuAi7NZNoUuw1JtAhJTY1gBcy3YRf6l4--H61s9oG6E7VQ8h9qEAbHXmURCakk8FPRYRQs3_HyHNlvGxTFuDwf6nWTCjzvfOen0NODfOZ2RlqUaZ04HwyY5wMsbvoskzAEzi-lK0N8DO6CwfBw7ss_buTE4DgZJspWp35HzZ9K3xlxX8QzB_Fyz7N5PPwrHc1lCww-EyZnYoB7l9GIxMJM0cbZMqFYq6077CSeOa1zJQZjhls7NBTXFCVju8DXTGGSziiGRtFomNgXJ7Q5f7luEgz8Wyc09tv9T2K6LraPEDYAFSADAUHwoYC2Yr85CT1t3_qoaEg6sFBKOQei7Oo9kobGpECueShlqbdCHawwT7jtxx7khQ5J7YkNToPxxIro42pdrWtnXfuhAXr9ojGATVhBE2ea_70dXeU_G5H22U_x_zW9BjYIJM0LdLkXx7Klu5zpqxDEbES_lDco59CmGgkABIt9XgVOzbyCpqE40tYdoOHOZLrsdmW_e8f_e_2b8Cj_DwYHj2yjQP1km2SCzR-_Ar-_pDJswB3s0EzAN9rZ6RBEMqTpXB64Rov7sxQeHPYUwPSUmtVT9fZvql-AVIkbS2nyb_6_3eMj0IqpKrUyjwEE_B7jq1KuMpc60kNfB5pt0Rg78S_mTsbHGLyUHtBJx9Sz_k_YPeiUTi_0tYI529_SzmYyhXFizBUze7D3Sd-oFnFFF9I5taxWV4hP75H37kDTLDkpEiUiOXKUV26YDP9c7AmXRi7ueTnT76_UzKs0NqIBhGubQ92a2Rm_gTSWAzZmJTKnFCSisGVexuEJmQevtoaqvPxmDcXIXO8TVJHyTKFu1_DzM6XZP39Cj2wi22YSiCXdirflTY68IIm2EKjEQMMPfs2j9100AnpOjeBX_-BSwY9DcUqg9caFNjngP12G4SO_fPL0PcPOsEQM1uMRkDLleltw4YkiC_tBsabLj9_pilxD860R7cK_Pie9n7_0OAVXYQTRFUKT3LcwHWBJhNUPs0OyvSnoInlnZzKjisvbNAGzj9QlN51Wo2zCqw5w9kApYFKLRwvUN0metDgW2Q0xjClnJWd0JGzuwQpbs8TmILwI-59G_DXL-WyD3DVk6b4wtsTz5JDIowvS2KjvpgAoNXQ3-OvUV8gEEB2QU39ei8pciB2tu3vCPpFfnaIBszDYPtfgYyIS12_k8ov3-k6OLlFyUiRVDQ5hR3EEcCD61_erbDGzYIxZ4yBrTPmIBqi4F6IyIn0GddE12QQNdy1_oiLzC9tn5gU5kKFaxVxCyUDBlc0drTYPOiiVFAlfVk7z2wnb5Jb7QFrn0FKYConEVt1xt3rNlPPfg_HeGPxwpoRL9Cmx6UVkeZFvirgHSn8_imY61hwsG5KyDxt8RyUS_yXevFRG_-98BvvYmpMoj8CU9vUBFVSe2CmBd9L6LcpOyhln3DsgJoJpYJRjGSmaT4zixIf__n1HoXDVeQ4_UKBvfYuOoJP3aytveCPNjshRU0Rv2j01Wx904roE_TbH7AdEHXNMnKnZFpE6PhvU-rZG8rZ_xkcVFfS_XUWEsfhF-vxiVUMFWovAkjRQo7QVYQWGZrkRjp5Qf9ZYR2mERzAJF1V8AU9Ocd3ETXRhTJtzdUvbzaizbJVgCaVxh3W8QWCM81KU_HD-CsmEcOS9HUeSoXvlGkh4uX7o1z0Igrxnb3y8Qh265XD3hD58m4Jn24TBMwsYbUWH_upbTr2HPZ1jfiE0msbVw9SwA6Khzsxv5RQ7a0&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT17UKdRBCeeIzvKaVeU9bJ2mnYp-Cx4VbrpZW95iRpwTPz_XU6FShvwON2eQrJM-9Z2SZhQwhBaQBNTrY6IeHyVJ1uHw)