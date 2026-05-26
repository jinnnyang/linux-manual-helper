---
title: updmap-sys(1) - Linux man page
source: "https://linux.die.net/man/1/updmap-sys"
---

# updmap-sys(1) - Linux man page

## Name

updmap - Update font map files for TeX output drivers.

updmap-sys - Update font map files for TeX output drivers system-wide.

## Synopsis

**updmap** [ *OPTION* ... ] [ *COMMAND* ... ]

**updmap-sys** [ *OPTION* ... ] [ *COMMAND* ... ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/2107750721996059831)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ChqYBBkQCauC9LvOajeYP86zwsAbhkM76hgHTyb3kihUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE4QFP0NbbyM600XfuHctM1AEuTQiDs-G9s28Ff7whCJ-Za6Mq2shGMp2kZcd-ySmbPxv3WoCHNXo0JgJopos5zF8DjVyeqMPSR2eJxYRMVFDI-C1hOQj2gEQ-hg0JWe3FT5yuYCGK4eVKt1Wfy6RZ_lVxBzJaFqzcl-p_ru5FS7gYqv1uE1D4vgYtCmNIei8CIJK1Dbu8lOyXcc9vsKoZ3N3Jzt7L1exbcydNZhsaDB-DUy1fNtKcfUfHbrClp3dRZ8pPdTF3Fz2d__77LZTjDWYF3BojV5_fYC6pfvXhFNpiqS3ABJ_9vfu5BYgFjOjd0VagBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB9i2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliYxICUkbKUA7EJVynMlZ205oiACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwjc3ICUkbKUAxVzTcMGHXMWHGbwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwYIATgBSAGqGBcJAAAAAGBP6kASCjE4NjI3Nzk2NDIYAbIYCRICi08YAiIBANAYAegYAYAZA8IZAggB&ae=1&gclid=EAIaIQobChMI4NiAlJGylAMVc03DBh1zFhxmEAEYASAAEgLOfPD_BwE&num=1&cid=CAQS0gEABaugfdPfgNWMhtLvrENZAwWjOb-vOQh23oip9Oozvp8PeFDNh1gXzjKkfijiG8XHCMml5cX7J7Joes4UuK00PjZ_1QfIuMAJ4ENYr2FByKzPzL-oiX5gdSfCtPUF0tGN5u4-NQYAwwxZYxJ_y8nVNo6dnE4H_uZe4IgRk0uCEr0DRgW-5in3yi2CT_W1Hl-GSS1HQeFs7hnLkhkHU6yCxepmv0xeccVoQETvfYCkWTJFhsQ4hNrtVyu0tnhbpZF205n0wdiy6TlEwMo1Oc4DpwgYAQ&sig=AOD64_2Q43TZC9AJMuOL99jHZVUSCTBo6g&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Fgbraid%3D0AAAAABgcmewQRCtS4AdFZ-KNS5T_AaTGN%26utm_source%3Dgoogle_display%26utm_medium%3D187358477983%26utm_campaign%3D23256855564%26utm_content%3D784063194941%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(home_beginners)_tm1(beginners)_tm2(workout)%26utm_adname%3DsokovitaCLV4_v1_cYM_dRA_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_336x280_03-11-25%26gad_source%3D5%26gad_campaignid%3D23256855564%26gclid%3DEAIaIQobChMI4NiAlJGylAMVc03DBh1zFhxmEAEYASAAEgLOfPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUHa99js1TSwNuSNeZuS8vsi9nGXIkcps5gTaZXE-iqUiQxwFLLkLr29C-IUmNvdBtNKsXevhBSv1455Rh88SuNSHRStzZK19y3IZjF_83omdWb4XEiulPBQ28K2q_uKWdH5fPnV5aqzzweruPx7hgdL1q-XtGxCKFFtVMRVRJIU3egSJJuFaQO37mnnfC7gZBU4Gijb7P069huOrutj6czfpN_JC1gzjE-XZOahSW5H1Qmi6UqKC2H4cK6gvabvt9F08MsVv28JQnNefQMQUiSy_FY76fSRhKx0xYtMXSofuLg-D5I5b0HR_lbSlZ3Ke0nngTpMeWGIBWaJvHLsQ4Go2CddK6BaIDuVSeb2Iu_dTT-rzrZrVac_0ZZ4jubhwc5_h4YAPqDJDXqCObzMbYtYiSSCllftYkH0c-cosSuwFxvoIx2xzODx2mzoYzNxhByeGbLgkNXOqY9kUnO7I77WEuReN0GRcszobXqURuFaq7tzE6Qj2c9UjPLW_7GD-aPQSCpfVKCLJmGQyeOGNSi5MUUapM-v_XF6XRdUKSRFBuHsnVw8oeuq4lYzdwtvT49RP3b3ODhfxg6VUDHqmMTSrIElLdWCR9Fi1L1-17vWYWNAwXCt301cLgUCi2aq2VbjETYrWYzeQQlqss0OMEtPExqPQaCaMsvtnC3rOSIgtkkZ518MpCaedZNRqybCgJkmutVWteUJF5OO4tXiqqRhEKc2prVHbdKO7AkoAGRYGl4UvgUYVCbgQoVoFdlrUgNO1reF7bcf3BEFxsgmwKcwkpxpebYSsp7h95atvafrJrxPZCCF2ey1ATRmsTqYBRs-mjYqqKJSvZqcBTitcHU_s6L08Rnfezoubjy4Y7mzfdoMKBW3TEYHg10qq1opnR0gvcxiXRGCpuwljr2T_4Bmr2CBgHVvq0K8PtlwGhDeYCxFOoZXqJcLR65IIIjS-S8307HRC2xGiy3JrmJPGAZks8HOG2hNrRVhweBqsje9EhRUnVFsWV-LJ8hnXjqyPQiH0kKhLo42yd68YT0JdQ5n18E3Olc3OFszNSRKRMuq5YH2sllnvWU2g6ocagjtcbXdzxgry8VH9WNVpCUuDtX-VuzdI5w3kb-ztb-QaF_Q-3CTVAwHz1IyLZpJv0KTE-k5NGawmXbJj3cKPBNlyrtdmcH6KtLtMP3OTnQusL2GjR2r9dlLxIZpVzEI4dwvt5WNQFR8uIsfvdKfgcHIDD_aF5ahJTA6HQCT3t1xA_4QnFrmTqg1tSMyylxXLGJd6Wdfme7PCNmyj2Y6GbzrZBumYrCH2rA6B0UXwVuczoaRx_Lj6cbEmnCZ1W5OYS6if8tvd8dZkgK-UfAx6MtH4cyMmfZomlk7af191n66gBy5FVzXA-eW_Mc75o2gOwnPeyT5SXG4hnNC23OvqvwBWVMUwW-0HlhypTdfOwvqya8fDdTKHohcf4vN6wF63j_9tPdJWPbYhTBZd07Mgwr_CQwe1xLKcnogaAcV9ZvLcb6IzxYD5TZ9UbTXOXjHxvbqybvb7EhgKWt1qmecSLbRx673gypiYwYwtjvy7eedXQRfFenG9Y8ZUUNgcZTboMhWBPYLJ9F2i6sV6X_uKzvhnc7i1qo55kk9fpX6yrQ60mRiZlg40yEN6vyinJRDeX36nWWJLMnPdwnM-RpiF61d1-cBgzWikodkeJLuNhrGyvA4_v3LXDXSbqGR3cvJ2K-2LV5ZgfzcyOrqdSeRQasYnArtbpwSmn3Ch7N6COYdqjCphrcb802dWhAgFQZNk1rSsOGXP_vbVZS4Bvg_QPjOPfZNqYSXqRQGDajZQ-UOfgs_SBksLZIkboHrQ1Y072NkQCVUIizcPtGKiBlnCL3qBYsbez-dqQqDaWof5N8_BjD7NRJ340_XPnxbj-kOa8ZWc4NMYgyortBNp1VdrnzNsvDgCZ5q0PFix7VsMlTghV6OAK8r4KqHkYgisxSOVexOahOUEdWysIuvXIl3180LJow4_FkUxPnAZ_aZVj6qpy0aYGRLeMLpCdUaGkO4A-zfOs1z_KtTrP1xWyzPXLdh0ebylF49pBA6ZHOvYJivnJZgbeFWmeXnorgfy1qi4Cu415a90p3zIQKnftE-R_NaAtXuTJwyiqs9Ysmoi0t1fX9bMKUb7VprpXd4T_hYjDPFSgMyJSy__LGEia4582-z5qYQaDkZ1cwp4-JDhqxBxG-mcQE_Ky6JPos99PP_g9DePb13QSrDPT0jI44gFfgZCycaKP_YqJV_1dggUj1EMhs4R_BK15BD-u3c37eOkHyY_bF4KbYQV2x5gUbB5sk8dTt1pj2T_P7WVymnkCaKHlQ0uoUKJAoy-6lxrGt_xb0SHz8LeoaJzWJbV6_3UWbWMvKvTCk5Axn_FOI4v3Ylw&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTIMaaD-XSpvvkNJkcbPySidyf_B2YfMrYzTfYpAaDad1gAlIRZZSM_pLMqB9KzahkrAnfKuHuH8LmEar68Ljan6Fr-Kw)

**updmap** is a utility that creates font configuration files for ***[dvips](https://linux.die.net/man/1/dvips)** (1)* , ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* , ***[xdvi](https://linux.die.net/man/1/xdvi)** (1)* , ***[ps2pk](https://linux.die.net/man/1/ps2pk)** (1)* , ***[gsftopk](https://linux.die.net/man/1/gsftopk)** (1)* , ***[dvipdfm](https://linux.die.net/man/1/dvipdfm)** (1)* and (soon) ***dvipdfmx** (1)* . In an ideal world, updmap would be unnecessary -- each of these programs would read the same configuration file to learn what fonts are available and how they should be treated. As things stand, however, each of these tools has subtly different requirements and thereby needs its own font configuration file. **updmap** creates font configuration files for all of these programs from a single source, allowing you to easily keep all the different configuration files in sync.

**updmap** reads a configuration file, ***[updmap.cfg](https://linux.die.net/man/5/updmap.cfg)** (5)* and, depending on the options specified in that file and on the command line, **updmap** will write generated map files to a directory of your choosing (via one of the **--*outputdir** options), or automatically determine where to place the files. In the latter case, it tries to use the tree where the variable TEXMFVAR points to. When used with the options **--edit** , **--setoption** , **--enable** , **--disable** , or **--syncwithtrees** , **updmap** will first write ***[updmap.cfg](https://linux.die.net/man/5/updmap.cfg)** (5)* and regenerate the map files only if this file has been changed.

## Options

The following command-line options are available:

**--cnffile** *file*
: Specify a configuration *file* .

**--dvipsoutputdir** *directory*
: Specify the output *directory* for map files generated with dvips syntax.

**--pdftexoutputdir** *directory*
: Specify the output *directory* for map files generated with pdftex syntax.

**--dvipdfmoutputdir** *directory*
: Specify the output *directory* for map files generated with dvipdfm syntax.

**--outputdir** *directory*
: Specify the output *directory* for all generated map files.

**--nohash**
: Do not run ***[texhash](https://linux.die.net/man/1/texhash)** (1)* .

**--nomkmap**
: Do not recreate existing map files.

**--quiet**
: Reduce verbosity.

The following commands can be substituted for *COMMAND* :
**--edit**
: Edit the *updmap.cfg* file.

**--help**
: Show a command and option summary.

**--showoptions** *item*
: Show alternatives for option *item* .

**--setoption** *option value*
: Set *option* to *value* , where *option* is one of:

**dvipsPreferOutline**
**LW35**
**dvipsDownloadBase35**
**pdftexDownloadBase14**
**dvipdfmDownloadBase14**
**--enable** *maptype mapfile*
: Add or enable a **Map** or **MixedMap** for *mapfile* .

**--enable Map= *mapfile***
: Add or enable a Map for *mapfile* .

**--enable MixedMap=** *mapfile*
: Add or enable a MixedMap for *mapfile* .

**--disable** *mapfile*
: Disable Map or MixedMap for *mapfile* .

**--syncwithtrees**
: Disable entries in the config file that refer to map files which are unavailable.

**--listmaps**
: List all active and inactive maps.

**--listavailablemaps**
: List all active and inactive maps, but restrict output to map files that are available in one of the texmf trees.

## Files

Configuration and input files:

*updmap.cfg*
: Main configuration file. In *texmf/web2c* by default, but may be located elsewhere depending on your distribution.

*dvips35.map*
: Map file for standard 35 PostScript fonts for use with ***[dvips](https://linux.die.net/man/1/dvips)** (1)* .

*pdftex35.map*
: Map file for standard 35 PostScript fonts for use with ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* .

*dvipdfm35.map*
: Map file for standard 35 PostScript fonts for use with ***[dvipdfm](https://linux.die.net/man/1/dvipdfm)** (1)* .

*ps2pk35.map*
: Map file for standard 35 PostScript fonts for use with ***[ps2pk](https://linux.die.net/man/1/ps2pk)** (1)* .

Output files:
*psfonts.map*
: For ***[dvips](https://linux.die.net/man/1/dvips)** (1)* . Soft link against *psfonts_t1.map* if option **dvipsPreferOutline** active, else against *psfonts_pk.map* .

*psfonts_pk.map*
: For ***[dvips](https://linux.die.net/man/1/dvips)** (1)* . Without information from MixedMap files. (Setting of **dvipsPreferOutline** ignored.)

*psfonts_t1.map*
: For ***[dvips](https://linux.die.net/man/1/dvips)** (1)* . With information from MixedMap files. (Setting of **dvipsPreferOutline** ignored.)

*download35.map*
: For ***[dvips](https://linux.die.net/man/1/dvips)** (1)* . Always downloads the standard 35 fonts. (Setting of **dvipsDownloadBase35** ignored.)

*builtin35.map*
: For ***[dvips](https://linux.die.net/man/1/dvips)** (1)* . Never downloads the standard 35 fonts. (Setting of **dvipsDownloadBase35** ignored.)

*pdftex.map*
: For ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* . Soft link against *pdftex_dl14.map* if option **pdftexDownloadBase14** active, else against *pdftex_ndl14.map* .

*pdftex_dl14.map*
: For ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* . Always downloads the standard 14 fonts.

*pdftex_ndl14.map*
: For ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* . Never downloads the standard 14 fonts.

*dvipdfm.map*
: For ***[dvipdfm](https://linux.die.net/man/1/dvipdfm)** (1)* . Soft link against *dvipdfm_dl14.map* if option **dvipdfmDownloadBase14** active, else against *dvipdfm_ndl14.map* .

*dvipdfm_dl14.map*
: For ***[dvipdfm](https://linux.die.net/man/1/dvipdfm)** (1)* . Always downloads the standard 14 fonts.

*dvipdfm_ndl14.map*
: For ***[dvipdfm](https://linux.die.net/man/1/dvipdfm)** (1)* . Never downloads the standard 14 fonts.

*ps2pk.map*
: Similar to *psfonts.map* file, but forces all fonts to be downloaded, so this map file can be used with ***[xdvi](https://linux.die.net/man/1/xdvi)** (1)* and ***[ps2pk](https://linux.die.net/man/1/ps2pk)** (1)* .

TeXLive configuration files for ***[dvips](https://linux.die.net/man/1/dvips)** (1)* tuned for use with **updmap** :
*config.builtin35*
: Loads *buildin35.map* instead of *psfonts.map* .

*config.download35*
: Loads *download35.map* instead of *psfonts.map* .

*config.outline*
: Loads *psfonts_t1.map* instead of *psfonts.map* .

*config.pdf*
: Loads *psfonts_t1.map* instead of *psfonts.map* and has additional optimizations for PDF generation.

*config.pk*
: Loads *psfonts_pk.map* instead of *psfonts.map* .

*config.www*
: Loads *psfonts_t1.map* instead of *psfonts.map* . (For compatibility with previous versions of teTeX and TeXLive.)

*config.gstopk*
: Loads *psfonts_t1.map* instead of *psfonts.map* .

## See Also

***[updmap.cfg](https://linux.die.net/man/5/updmap.cfg)** (5)* , ***[dvipdfm](https://linux.die.net/man/1/dvipdfm)** (1)* , ***[dvips](https://linux.die.net/man/1/dvips)** (1)* , ***[gsftopk](https://linux.die.net/man/1/gsftopk)** (1)* , ***[pdftex](https://linux.die.net/man/1/pdftex)** (1)* , ***[ps2pk](https://linux.die.net/man/1/ps2pk)** (1)* , ***[texhash](https://linux.die.net/man/1/texhash)** (1)* , ***[xdvi](https://linux.die.net/man/1/xdvi)** (1)* .

Web page: *<* [http://tug.org/texlive/](http://tug.org/texlive/)>

## Bugs

None known, but report any bugs found to <[tex-live@tug.org](mailto:tex-live@tug.org)> (mailing list).

## Author

**updmap** was written by Thomas Esser
: <[te@dbs.uni-hannover.de](mailto:te@dbs.uni-hannover.de)> and is in the public domain.

This manual page was written by C.M. Connelly <[cmc@debian.org](mailto:cmc@debian.org)>, for the Debian GNU/Linux system and later slightly adapted for teTeX 3.