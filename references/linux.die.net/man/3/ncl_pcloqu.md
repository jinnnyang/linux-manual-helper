---
title: ncl_pcloqu(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_pcloqu"
---

# ncl_pcloqu(3) - Linux man page

## Name

PCLOQU - Draws characters of "low quality" by calling the GKS character-drawing routines. No function codes may be used. Using PCLOQU to draw a given string of characters will create a smaller metafile than if PCHIQU or PCMEQU were used; the results will depend on capabilities of the translator.

PLCHLQ is an alternate name for the routine PCLOQU.

## Synopsis

CALL PCLOQU (XPOS,YPOS,CHRS,SIZE,ANGD,CNTR)

## C-binding Synopsis

#include <ncarg/ncargC.h>

void c_pcloqu (float xpos, float ypos, char *chrs,  
float size, float angd, float cntr)

## Description

XPOS,YPOS

(input expressions of type REAL) specify positioning coordinates for the characters to be drawn. If the internal parameter 'MA' has the value 0, these are given in the current user coordinate system; otherwise, they are given in an arbitrary X/Y coordinate system, as implied by the value of 'MA' and the nature of the routine CPMPXY. (For example, if 'MA' has the value 1 and the default version of CPMPXY is being used, then XPOS is a longitude, in degrees, and YPOS is a latitude, in degrees.) The argument CNTR (described below) specifies how the characters are to be positioned relative to the point (XPOS,YPOS).

CHRS

(an input constant or variable of type CHARACTER) contains a character string to be drawn. The number of characters in CHRS is taken to be LEN(CHRS); to use characters "m" through "n" from a character variable CHRS, use the FORTRAN-77 substring notation "CHRS(m:n)". The string may include any of the 95 characters space, exclamation point, double quote, pound sign, dollar sign, percent sign, ampersand, apostrophe, left parenthesis, right parenthesis, asterisk, plus sign, comma, minus sign, period, slash, 0-9, colon, semi-colon, less than sign, equals sign, greater than sign, question mark, at sign, A-Z, left square bracket, backslash, right square bracket, hat, underscore, backwards quote, a-z, left curly bracket, vertical bar, right curly bracket, and tilde. Function codes, like those in calls to PCHIQU, may not be used.

SIZE

(an input expression of type REAL) specifies the desired character size. If the internal parameter 'MA' is zero, then the following comments apply:
: 
  • If SIZE is less than or equal to zero, its absolute value specifies the size as a multiple of a default digitized size on a 1024x1024 grid, on which blanks are 16 units wide.
  
  • If SIZE is greater than zero, but less than one, it specifies the desired width of a blank as a fraction of the distance across the plotter frame. This is the recommended scheme.
  
  • If SIZE is greater than or equal to one, it specifies the desired width of a blank in plotter coordinates, as defined by default or by a user's call to the SPPS routine SETI. Note that use of the routine SETI is now discouraged.
  
  If 'MA' is nonzero, then SIZE is the desired width of a

blank as a value in the X/Y coordinate system in which XPOS and YPOS are given.

Note that SIZE is defined in such a way as to be consistent with PCHIQU.
ANGD

(an input expression of type REAL) is the angle, in degrees counterclockwise from the positive X axis, at which the character string is to be written.

CNTR

(an input expression of type REAL) is the centering option, as follows:
: 
  • CNTR < 0. means that (XPOS,YPOS) is the center of the left edge of the first character.
  
  • CNTR > 0. means that (XPOS,YPOS) is the center of the right edge of the last character.
  
  • CNTR = 0. means that (XPOS,YPOS) is the midpoint of the string.
  
  Note that this argument is not quite the same as that

for PCHIQU (though it does include the three most useful cases).

Upon return from PCLOQU, all arguments are unchanged.

## C-binding Description

The C-binding argument descriptions are the same as the FORTRAN argument descriptions.

## Examples

Use the ncargex command to see the following relevant examples: arex01, tcnqck, tcnsmt, tcnsup, tconre, tezmap, tgflas, tgrida, thafto, thstgr, tisohr, tisosr, tlblba, tpltch, tpwrzi, tpwrzs, tsoftf, tstrml, tthree, tvelvc.

## Access

To use PCLOQU or c_pcloqu, load the NCAR Graphics libraries ncarg, ncarg_gks, and ncarg_c, preferably in that order.

## See Also

Online: plotchar, pcdlsc, pcgetc, pcgeti, pcgetr, pchiqu, pcmequ, pcmpxy, pcpnwi, pcrset, pcsetc, pcseti, pcsetr, ncarg_cbind.

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXFMeCFIHJPlwTl2jH-mM3epRFPjpYGdYHewqfBBbU1Wl19OdMimehAtULcZsM1a0e-75peC1Sj1HvoonKpf9lICfsKCz2XlXrQg8_WV2aRXQWlTJJKIyecsNyGE41MEuHOBLtcExvnP2oRp81o6-CRDoZ6aLpeiC5ccNt4WuxACmULQHjx7woMYxxzO_Rv4kS_7DEma_fl_9EpAXPdWfg5SBU2wbbHEC-38zN98dT85CcYudLijSOCnNxNoWgmyZJpMRkeVUiRsfPm4EM8ZFraeeSphScw3VeF65nOa5o0U63XoU02aX28WG8kYwVCD_BEU3z3xGgN_MKRywkZ1IKN6OvNHQwEdeOKItJT1ox66a-GZYTotHRXnbsY4EF6DNPbKc1Ug0-t5ScaZRXfggxzZRO8l82zfvVmyNWImcLluhem8J7bIWqb52WJO0-ddiQ-Le1xi16H-BwOSevWTvkAss720uafRqb8dzBfSRcFz_AjxCnliFdf3pwAvv4lX-09ZUhNcciWlegAdUFk7tMUZGKIWnFPymB3rDP1_E6oT7S1fAFWGmWhBq_RPRUmlVVW0kgxSd7eFUNRMimZcyhg8SnyJ9UPjUxCkq4Mk9TKaHfKrLFt0qbXl6ItEbfeFL2m_JzH9K65tL320vcyIarV2-o-n1Xvi1OVo9RIOICdt6lQ7LVCfkWZFRQt-W-GZlm_WcoiZ60a8P-ShpHebA7sHdtobFlJZzI41RAzcOcEW522ASAh_b4zhhklDDkOCRTu0W0rW9bjs8zBESKD6obzULogdRPvKEXFG4AQOaae_hXpFD8BwcXCvPsT7TG6auNGhG26DwYr-SYr2aVAYyUOlXhu1FQ_smmL9ARix4HIyFMCHYw43KYfSSI8_SfBnaNU9oZkAx0OFaNrBze8VUa9hNK--EuldzHzzHQod1si_8tkfW1-x8553rVAAciwXnftqMoYWO-nLo68Eb7O4018rk57h_N5hj88Ik_jpP2SULME_9KHen1a8FYjhvIBc7Yj4OzTlrhyFr8V-D0YejcRAHb6qjCk1Aj_uHfr_y5vEiUs1lFTNJ-tL-xEt4QBrX3aHKhGP8AMg7hRVGb-06DyOSRiVKmGGtyW3LyJ7Jo6sZ-SOSo-uaqNS7effVc26uxbIxxlgrlHHCEk8Waiaz1ch-1J4mSVy8pTT0rsY8sRIluQOIc7D774MHa7Ajw9wfdQSq5cSkwOOGFjnbqBNCJaAueDsbeZakXFNbqKa75IvOIcbrWV7J0mza6oDIdjh1H8ZgBAhkOQC-hW8soht0kV0l-cv6QFiQnU6mnkPeG9RHItaGBvXgrw7N_AqyV0WB5yufXxNvBn9OQntCkQvYLiyk_IW0Y0d0hpF8U78PA6bvovGKiTsPPHa5KFa3_UkVsee_sZEMAU1m6SDpxPa8ZlUY-3X6KgmpxRs7LUMC7YYvqLynC4pbh3ptIcRNF2T9ex6wkhNCdfYbtGKBcEsXRCzT88f-UBNG-vLGhUvO6S9eiZ3ZMmz8M99aMLosn1UzDxFHb9t26kHHFC-ixfLyiQYt6FRSLLdy7paohr5Xud4lJKPdpMqd0pLhMdUt59jW37F2RSIVHOfTLydLS-Kvjpa79viXofM3P6Yw5t4ggQ2S8P2TyFiP5RRpOopf_iuUI1IV-rI0MMG0wEG0dBLQ-QdmveyCA9799zTYeb7mm0t_B0ct5t5Y4RdoS1cOLbUchhGGEdSOYINeZsf6y_66l9KedXKzVI3LJPETovz_RMvrZQFOhjWrI6Okt-1mwAUylg6te2UeSSEJ3H9udyEPv4DFC5bnpL51ZbHhzIgGS7teIdnA6ib9LqfNZzDntij3TSfCQMNwz0aDsBA38I3ze5eXjIrmOL64j9HLDEnihc6zzgdphg7Wi7gTZ1o-C2EdNkb9O_hhE3F4vibM7W_nGmpS0UHKIdQRU0hInXFPrADUuFSiRjUA5wpirLn4erPS3P5XJB8AcxNFzc656DXlacEgtNhDRkiyWYclgoMvBLS6lsm5a1MvLAEEJcd86BzgDXxn1iYgO5LVAWSbnh5xVTW3j_7wuTmaqwDuESMClXGoyTygTEFPKYlDr2HKKAjrCwvcbpYQ6S9wo0hGFqrT4hOCUk69jmyV4uI9i2HENAxplTHzirJ_PNswSoseuQvvBFQIXId3QZAo--nvvn5pUsBnlQM0dt7p4em99UrY-fR2eNAnu_qoPk3IHDcXlqSN_VQEklEn7OXxAS-mr_Z00ddzAg38lOUWZJPTIjF3YWdBD7fb3jT8KPhl01ZPFURb3PtT8jTZvhtM3V5eKxJMWHFvb2YkCX_ZSh6ULzxZRfWSD2UMgNr_TJvFxcP6nuf2vqGbuZmMq4Uqt5BJ3pnq2SNIeH7fG_X000N0Kw4y5nL2JCLnHWAs9BgHCQsAMEvN9LyGkJDiZjtIrGJSfCFo2MK74vwnfE0DBXOcrfiZlQjoc5lwrq7Wbj88PZRPTOChZ4hf0HLaCJle-H_g&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSSTz0vKHEE58nlQMF2bdz6L4FhH-HQXkCwHDwLUAG9man5nZlgnAtD4iq4tuxjIAadVUG9JT3LV3vDm7kcqaVuIjbvCw)