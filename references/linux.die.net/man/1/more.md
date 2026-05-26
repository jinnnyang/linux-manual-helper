---
title: "more(1): file perusal filter for crt viewing - Linux man page"
source: "https://linux.die.net/man/1/more"
---

# more(1) - Linux man page

## Name

**more** - file perusal filter for crt viewing

## Synopsis

**more** [ **-dlfpcsu** ] [ **-num** ] [+/ *pattern* ] [+ *linenum* ] [ *file ...* ]

## Description

**More** is a filter for paging through text one screenful at a time. This version is especially primitive. Users should realize that **[less](https://linux.die.net/man/1/less)** (1) provides **more** (1) emulation and extensive enhancements.

## Options

Command line options are described below. Options are also taken from the environment variable MORE (make sure to precede them with a dash (''-'')) but command line options will override them.

```
-num
```

This option specifies an integer which is the screen size (in lines).

**-d** ' **more** will prompt the user with the message "[Press space to continue, 'q' to quit.]" and will display "[Press 'h' for instructions.]" instead of ringing the bell when an illegal key is pressed.

**-l** ' **more** usually treats **^L** (form feed) as a special character, and will pause after any line that contains a form feed. The **-l** option will prevent this behavior.

**-f** ' Causes **more** to count logical, rather than screen lines (i.e., long lines are not folded).

**-p** ' Do not scroll. Instead, clear the whole screen and then display the text.

**-c** ' Do not scroll. Instead, paint each screen from the top, clearing the remainder of each line as it is displayed.

**-s** ' Squeeze multiple blank lines into one.

**-u** ' Suppress underlining.

**+/** ' The **+/** option specifies a string that will be searched for before each file is displayed.

**+num**  
Start at line number **num** .

## Commands

Interactive commands for **more** are based on **[vi](https://linux.die.net/man/1/vi)** (1). Some commands may be preceded by a decimal number, called k in the descriptions below. In the following descriptions, ^X means control-X.

```
h  or ?'            Help: display a summary of these commands.  If youforget all the other commands, remember this one.
```

: 
  ## Space
  
  [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVK-mvRDmQXgofpqSAqv6eiT4FgY7RNYZDVfvvQOhPgiIPQPID4ZC2ws42TM5oy_sesA4rTm070dWHX8XddOVlozNGh78ICLz3B3qiHAHf8TTEBBPMs21iDokH3P7fmRvCUDi1ihUS4mZLiaLL_tA95vFlOXQE1scRbbU0fdnPWaoC6hKAGRhipSLoU0OCfBxBV2b-nG_w-qYRq2mjRmvu01z3yyT5VQmaFJJJG11lFeYAokhy5kSXLfWRnsV1LA_VKAMKvyOL9wMXuzhRXiQ4YfJroORxjUiHglAH6BfGf4ZT-cxgyMzgviOhbDAZxHBh1lIR1WK-pcmtk-yrq2ZR12MFvlWQybU5wkvveTAuU3M7ByyzXEP2HNgTSIm_TyhjARJTyx6it_owwkiaUfS5huVTBnd56zFbFdkdrNTNQBqZFZ8npdWNXJsCC2_YJ0cXP8of2wsC6xsLZnM0hmL_31VM5FE4xhUgrAWy389VSmwNiCxipPSBNY4vhlyvTMOOxtaReMyJ1jHb_VxADaZjpzAvC8GWHNzi779GUXeXiJatAqIDVi9vbEihbZuvrMPRdItlI8X-m6wcN0-ZZHPnF1B6JlxisTq2Ss88fnEViqS-cCRpTTLODT7tR4Wlw7cX2rS6FkZGl7X7AVtinLP7h3j4a2KmbTQirUJh7Q6Ev6LlNr3hzbDtYgAsAJ_0XJwB2JZ6585LiOo5MqDG7gN_KRaCKDtu28KNpGmgi5GSbe82VuOu_xH3yt5vm8wSjZR3gvjobGXx6TSFPmsSp5PGnVX8R7pNnrmpa50BVri4_9vj9Vovcu3OXiH2L8SlMXKbcAshAKnWJLx9EE5pih_0rM_vRMavjD5Pahj8LKv60VTSCV88Zi8dFa3neDipgBp7ILy-EQFvkv-k3ZtQkyqECqFGrA0CUh1nDZyieDzUkZ37wDSw45u-IeuQOt1ZgYgOlesEAbZh4y3llOkbK010HgVnVkrQD1GUCvJNsW9-LK9tWISG6D7tw0tdOlGykxBR7niwECn_RxckeRCvOwSObjy3JzKYy2LXNnieAUl_UMy-DXlOpxNCUZkAeF_fAwA8XCaLMOkbPwdjENOoMr6uUFfPljz9SAZpLC0THkfxvGZzUWlDp6avxS_6rilxse1254WqgFxo2th7TdTNd6i_ToCQou5OsPd0IXGqQoJK5Tlfol7K9P-q8ku0xZi4gS0wqkndocJUvlpayMSUC_2LfXE8XQHfrXZb67iVR3iC8VrDQuyqAKM1xOPD0nJmdID0q8y5suQyMtRzHXbrjLWHXL-zdYDxyYyK3R_iiY1UVnwlMd5HZi6hGBGSczuGYkC5Q0nEM-ZA4-3n-v4GsxpW3f7NyWTfO-t3Xq9RaSfi-aF8qJ6i7rvwhtuOyqF_rsZDy0xfEv5PoGOfM-vwfmlEcZWEjVT1-h5vTe19EAAKQhb3Ucy68kPZLQNFehKxN4ay4uTFs9Q47X9M6vLfsnT94EhJ68LSUwyIiTh98xb5Ms-GQjZcaUl36WN7DYczzbF6sDms-63Hs_HsHmhKKI9gf7r5gnBtm98NDKpiqGGwIi99wnBebltWNqLZ59q_YgvjGibCReSunw38NYfqzr69LCW_hlrUspFwJsq8OcCwKusVbOJt8yGgXk_F0tVn8x5of1rTEf7g6FTu2O1bCiP-qTwG4bmzCUSaRAM-_u0F6XgJU6L1s6M-_JN0IaUGkMJ5HIgQPXlsoh4Z3lP8Tj3UkqqsX1m7Twirm2inztTHSsZ8BZZOI5BvcVmNTm0QvexSx1t_Z5aWCYw4kO_nrh3y0tR-mHnwyPx0jD2IDaoHlu2rQy06PKiDPbh2CF7NfkvV4gFz7L20VKi0FzJ_Nah-yZ_ggHDiIHY5dqF7UhSuadov4Efgy1dgpwAC4W0UQIz1GtZDM6wUigFgYvcSuiHrK8O2CML5lXxQEGtkhX963_mo4yne-SSYReyWQo-3IqrUmEN_1C6SktpHvFPK8rD6pA-pUq3UNmQsvDU4HbBeb8gF6oODEAWUSRqgyKeun9Y2k9u_-FiLhxEu75QQNTE05vGY_bPdTAJJSEIUpfe6bR4auorQwCyoN-1tptmHrCBiFJK_CaoAD7YL933TGUI-CH_TbEnQZDajl-7NNhCEFhP9U2CLWBbyIgGHtXb-IxdfTcV6WY-BPgMvjKJYLDOK_bRIzSWz_wpLfkoQnHhVYCb-tT2QBlUjBPs_ULuc0lAvifiI6ITu7FRDHFODUsl_a_PhRSY-ETAeuqE7m-0aae5yh1nbMFrppMDrdLPuH0wAlxOE40sYJCrAvkEaVNeMojrz3xR-Q8Fpq25UIDZWpKJLOEZUVea7iHTHc7nbGjroPNJArsCZ50ybZyVyfoblbiWoFz-ynpLhdkphpA8qHE85Aw1o506bABZiaep4sWqStW9vS__UAitMk99MMzXxIXZ3km1Urt0C5pYe4Ng&opi=122715837)Learn moreReplayLearn more ' Display next k lines of text. Defaults to current screen size.
  
  **z** ' Display next k lines of text. Defaults to current screen size. Argument becomes new default.
  
  ## Return
  
  ' Display next k lines of text. Defaults to 1. Argument becomes new default.
  
  **d** or **^D** ' Scroll k lines. Default is current scroll size, initially 11. Argument becomes new default.
  
  **q** or **Q** or **INTERRUPT**  
  Exit.
  
  **s** ' Skip forward k lines of text. Defaults to 1.
  
  **f** ' Skip forward k screenfuls of text. Defaults to 1.
  
  **b** or **^B** ' Skip backwards k screenfuls of text. Defaults to 1. Only works with files, not pipes.
  
  **'** ' Go to place where previous search started.
  
  **=** ' Display current line number.
  
  **/** *pattern* ' Search for kth occurrence of regular expression. Defaults to 1.
  
  **n** ' Search for kth occurrence of last r.e. Defaults to 1.
  
  **!<cmd>** or **:!<cmd>**  
  Execute <cmd> in a subshell
  
  **v** ' Start up an editor at current line. The editor is taken from the environment variable VISUAL if defined, or EDITOR if VISUAL is not defined, or defaults to "vi" if neither VISUAL nor EDITOR is defined.
  
  **^L** ' Redraw screen
  
  **:n** ' Go to kth next file. Defaults to 1.
  
  **:p** ' Go to kth previous file. Defaults to 1.
  
  **:f** ' Display current file name and line number
  
  **.** ' Repeat previous command
  
  ## Environment

**More** utilizes the following environment variables, if they exist:

```
MORE'            This variable may be set with favored options to  more .
```

: 
  SHELL' Current shell in use (normally set by the shell at login time).
  
  TERM' Specifies terminal type, used by more to get the terminal characteristics necessary to manipulate the screen.
  
  ## See Also

**[vi](https://linux.die.net/man/1/vi)** (1), **[less](https://linux.die.net/man/1/less)** (1)

## Authors

Eric Shienbrood, UC Berkeley  
Modified by Geoff Peck, UCB to add underlining, single spacing  
Modified by John Foderaro, UCB to add -c and MORE environment variable

## History

The **more** command appeared in 3.0BSD. This man page documents **more** version 5.19 (Berkeley 6/29/88), which is currently in use in the Linux community. Documentation was produced using several other versions of the man page, and extensive inspection of the source code.

## Availability

The more command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

Linux 0.98 December 25, 1992 Linux 0.98

## Referenced By

**[bzless](https://linux.die.net/man/1/bzless)** (1), **[colcrt](https://linux.die.net/man/1/colcrt)** (1), **[dbview](https://linux.die.net/man/1/dbview)** (1), **[flea](https://linux.die.net/man/1/flea)** (1), **[funzip](https://linux.die.net/man/1/funzip)** (1), **[grotty](https://linux.die.net/man/1/grotty)** (1), **[html2text](https://linux.die.net/man/1/html2text)** (1), **[iftab](https://linux.die.net/man/5/iftab)** (5), **[mailx](https://linux.die.net/man/1/mailx)** (1), **[miff](https://linux.die.net/man/4/miff)** (4), **[nvi](https://linux.die.net/man/1/nvi)** (1), **[powwow](https://linux.die.net/man/6/powwow)** (6), **[texdoc](https://linux.die.net/man/1/texdoc)** (1), **[tnftp](https://linux.die.net/man/1/tnftp)** (1), **[txt2man](https://linux.die.net/man/1/txt2man)** (1), **[unzip](https://linux.die.net/man/1/unzip)** (1), **[xterm](https://linux.die.net/man/1/xterm)** (1), **[xzless](https://linux.die.net/man/1/xzless)** (1), **[xzmore](https://linux.die.net/man/1/xzmore)** (1), **[zipinfo](https://linux.die.net/man/1/zipinfo)** (1), **[zmore](https://linux.die.net/man/1/zmore)** (1)