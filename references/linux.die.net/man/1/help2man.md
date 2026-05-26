---
title: "help2man(1): make simple manual page - Linux man page"
source: "https://linux.die.net/man/1/help2man"
---

# help2man(1) - Linux man page

## Name

help2man - generate a simple manual page

## Synopsis

**help2man** [ *OPTION* ]... *EXECUTABLE*

## Description

'help2man' generates a man page out of '--help' and '--version' output.

**-n** , **--name** = *STRING*
: description for the NAME paragraph

**-s** , **--section** = *SECTION*
: section number for manual page (1, 6, 8)

**-m** , **--manual** = *TEXT*
: name of manual (User Commands, ...)

**-S** , **--source** = *TEXT*
: source of program (FSF, Debian, ...)

**-L** , **--locale** = *STRING*
: select locale (default "C")

**-i** , **--include** = *FILE*
: include material from 'FILE'

**-I** , **--opt-include** = *FILE*
: include material from 'FILE' if it exists

**-o** , **--output** = *FILE*
: send output to 'FILE'

**-p** , **--info-page** = *TEXT*
: name of Texinfo manual

**-N** , **--no-info**
: suppress pointer to Texinfo manual

**--help**
: print this help, then exit

**--version**
: print version number, then exit

EXECUTABLE should accept '--help' and '--version' options although alternatives may be specified using:

**-h** , **--help-option** = *STRING*
: help option string

**-v** , **--version-option** = *STRING*
: version option string

## Include Files

Additional material may be included in the generated output with the **--include** and **--opt-include** options. The format is simple:

[section]  
text

/pattern/  
text

Blocks of verbatim *roff text are inserted into the output either at the start of the given **[** *section* **]** (case insensitive), or after a paragraph matching **/** *pattern* **/.**

Patterns use the Perl regular expression syntax and may be followed by the *i* , *s* or *m* modifiers (see ***[perlre](https://linux.die.net/man/1/perlre)** (1)* ).

Lines before the first section or pattern which begin with '-' are processed as options. Anything else is silently ignored and may be used for comments, RCS keywords and the like.

The section output order is:

NAME  
SYNOPSIS  
DESCRIPTION  
OPTIONS  
EXAMPLES  
*other*  
AUTHOR  
REPORTING BUGS  
COPYRIGHT  
SEE ALSO

Any **[name]** or **[synopsis]** sections appearing in the include file will replace what would have automatically been produced (although you can still override the former with **--name** if required).

Other sections are prepended to the automatically produced output for the standard sections given above, or included at *other* (above) in the order they were encountered in the include file.

## Availability

The latest version of this distribution is available on-line from:

[ftp://ftp.gnu.org/gnu/help2man/](ftp://ftp.gnu.org/gnu/help2man/)

## Author

Written by Brendan O'Dea <[bod@debian.org](mailto:bod@debian.org)>

## Reporting Bugs

Report bugs to <[bug-help2man@gnu.org](mailto:bug-help2man@gnu.org)>.

## Copyright

Copyright © 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005 Free Software Foundation, Inc.  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

The full documentation for **help2man** is maintained as a Texinfo manual. If the **info** and **help2man** programs are properly installed at your site, the command

**info help2man**

should give you access to the complete manual.

## Referenced By

**[nosetests](https://linux.die.net/man/1/nosetests)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXuNStRRCaYSK3IgXdRIsqDztiCYaUdUidk-gC0R18aktzK6ibShL29ny9OORIPUOt7dm3NyfHXuV-_ZkHec5wrWBThu1KztCI4c1YGo2AQiip5fSBJyAgDdmuz8NiuXxZbYIjXhnkwKt_B11W1cj4oBvk_oljudxbe4sMS3HFrediWEtowsynOBbUDRoTJSoN-IzlVg0kFAVfVlSYQNyjiXTOgd5VzDSJJyd331jM6M_gZNmRx_3Ixr27wA3aUrN7En4fL9ZVOq_5AUM89QKMS3JytsmnF7H7h3qRmRVLe4VPlBHkd0Ji5xeoNpbjVxmyHhiCic140r3iIc-2Tl6NgxRzbQ58eVc7kB0CSLGDlr8O7IdizHd-mJ8GrdIZFAmwvehPYirriFkMejCSQw9ozKhNNBcERY3ZT5xuguNorDOlLjuxNyGko5jlVTWXAZCtUHkd6HOqadjkzRcsBGeVz_DPlzN5ncruPQ0Vi8It_XM0gcJk-TtVQUpDebJLwes8zi6KjRNqX20MFEa1GkDgHnfGFG_XoBjUxciCUPuD6099FTP5keRGdtl-TXn9iNYJrP_gkXs-ANmLp14xJ0Pkwqlklqt60nK_KCQq_HyhWZX9NIlRDt1kvz_0whY-qTR8WZQMm-k1ksaU8pS2PtpSu_Hl2Gy_sHBBCUufxEWtBJwFahJQmuLlTDLei2AjFfP6db1HsrLXEAFOhHBlFYdwIc539TyUcIf-KY4FbucvdY70yzeWCIqCNA2rhlBS-JVMl5GmYDZQtw44biDFJUzu72kOrGID50abxc92_vfLMFwTArvP_0MRMds_3uzwYDDCPFC5LkK_MvqwAPde7HvqQViycgRvHKY4MMlYmxFHO-syHM0B_9TRNt-qNA6Y8eYrYpbPUXF_6IVXsC4ocoB66n1gKAyaBHYctJzwv4KQcbQ9319KkuOfAFmI_gs3I2Dk6jAxO8xHxDn4_08JjElHRoo94D-vi5kp60zF08FYyHZM8gx9OqlBrgTMqseymaD6Sk12PX9xpn2qwd6oU8F9CsESqmHNluKyDlcp86NjpAFyotun_YrWFOatZPsCahuU-rrGycVLoMWmolWJ5qqDjMzGMcAihec8ps0_kW0Go27ERwl2w7T7Qz7aWKAhTb54z2_qJZHtvAnY-agoGFAeZ5ZyP7OknxLrEMEpnLjWVBp-80rGkl5CGdnTVao3-xs67RnkWHE_xXIgH2YMKgfmFIpeFv3IJL3OrPuD7sjrtIDtc9LJyES8NpdgcKqZ2PtSRArQ6S4daNNb3Pk2_KcB1PXk__C4biuVktOEitygF5HpGmJSlAU5tXClcCmZe_LUyqPJgDGWCoXG7EENjW6lqMhRVDqsKykreVwPigLzKoOGtUOP4T6lqcxgR1X6TWPj2WjRiZU0cn-COlnTSlR_vk1PmPk9N7XMu6qE9JiDAmbXW6Lrwham-jkt_naN-gt5N_2nudqtLbsWZcMWUdYjXXVPlC_7DE62XFqPZXM4_NULXSNel4-pipoCeEGvdCrUCfIEni3vX_44y9Ry69zYtLiPIun8eUkRK3HC7V41tY79BFgCCl6eLzcRtjEreA_ri5qQf5jOzbiI6D69abAl5oQPcnQeEqEeAsuM64gfjJ2mZaIzXONLW552k8f7tRLkzcOFqEvulNH5JOdqbW5Ii-ztJB0vcFzf7DjVrLFdPMkeuwQ0uRwbJkSiRlGf1ZQL-bP0t-RU95IyfVuQS9Mf4bxN0WKoJFT4EFUekNmX99rT900E9Uk0Dlg9rvsmow7Dcynz9PyzQl64EOYu-Mc7XZkYL_LFWUyC7t_6B2f4tRwB8qQ0-Kf_txDy_jo0jzEosxLdUzmvNPiH4LrdztguBfKlkA-pQ5jawkeM68q6wWNN8y89juHEqPRMdC5UvOwDP5PUrmaZl8YRf6NfEm4MPlmbfEWSFa65wzZfrjNasZdcSa1n3mZ2Y_a_jvQi-ibdhdxPLJelYnjgvW2wT0PG8-dBw0O7t5IJCezJEeiOvquZTLj0e2mOeZTJW2tA0XFBI7OnkJu73O9auJdWETz4IPg6eBKy-gn4LlLattmWY46HurMvBdq3W-a1fivrgr-1imDfDjtybzn3dtFXKJXJyeIUgR63v30KQX4jmuCFhNHfP4VDO6QxTgHwAkKt3rGqm3DY2_s0ofTSvjSMs75I0r_XVaOGx_mVXPBt3ZWx5l1bMfcX3CDkswbHujjbxNQYwmoli4AM05h7RiVNpr9lB5BCauNaC7L5Ao1-DgOYe-GQ3aYOHnDksV-Pol5pmYqLp0FLVUlcAkADQyNrSPppnm2oLxVPfQEdWXHzrYzeGUrV-4shP92g3KqH9_UnQjTLR-Cuq4eX9lSlWcXCSC4JLfC8V3z_TXJkfi8FPHHY1R9GrdLtY5oGJUDMlgwRQV9s0LumS7n6b8tRCOFZD_m2M0_wKtVy96_Me8qcSgXpNFVLXO695K82qq9P2GimjGPVGtBOEaZeKDOPW7SdRDfb8V_vNp6FUMABz8qJGH5qsqS-CSiMFaL8&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSs9ufDRTldfbWmS0zlYKlNHWw2b6jSid8DQlepC7VVxlSmLWM38Y2hA05J8yOSdrp9uQ4RBhSG1qTgzbjZm81q4_FtxA)