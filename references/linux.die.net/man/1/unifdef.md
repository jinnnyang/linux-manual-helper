---
title: unifdef(1) - Linux man page
source: "https://linux.die.net/man/1/unifdef"
---

# unifdef(1) - Linux man page

## Name

**unifdef** , **unifdefall** - remove preprocessor conditionals from code

## Synopsis

**unifdef** [ **-cdeklnst** ] [ **-I** *path* ] [ **-D** *sym* [= *val* ]] [ **-U** *sym* ] [ **-iD** *sym* [= *val* ]] [ **-iU** *sym* ] *...* [ *file* ]

**unifdefall** [ **-I** *path* ] *... file*

: 
  ## Description
  
  '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CzqDTiUMCau_kN5iJ3NMP-c2XkAn6-46BhwHG16TcgBUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3gFP0LYecrInluvwmrti9C7pMwt4lfv3rFv3r760c3QkSptoymPZRo7VpfdMTv_H2Zybz7sFDUyzyVIUx1r_6il8TDsnrmJIGR6bwD5AK860ukh27L4Z98woNs8RmyvRE-9Gm71QStqAjJgSIZTEcjhLDA_4chtczGrV2uTYssh-XntfsZuKwVZp-IpX10MZebNxBYWSNaxrPXzHWM7jaR5z9yZ3ej-7Htb_AXyA_ppeRBhoTKuLEMFAtwQ4VteGKfaUhgD0E5cm-_Hlz_e7xTYSTWsw6lYoAIloJ2fgXgzABJPml7TRBYgF3pPPkVegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljhuLzYkLKUA7EJVynMlZ205oiACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwi-0rzYkLKUAxWYBHcEHfnmBZLwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAyAAFQRIKMTg2Mjc3OTY0MhgBshgJEgKLTxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIr8282JCylAMVmAR3BB355gWSEAEYASAAEgIoMPD_BwE&num=1&cid=CAQS0gEABaugffuW4JyzOF1OiDYSuf2U8V5TPPXK2j5hBOqdKLNj05YO_t16K_GHb1BiHIpJ8Ds2wLZR4ooFQoAohEaj8Eo1PmxQwy7JD13663Hz2WzJyeUFDGg7Do-dQJGbiLGEcc-veY5P-mw3RGYjTSy1qx4f9LUD6bItMWVVHseXi5HnG2W_itJs7tgyKp9IjFS8tPvWsxj7qA7mKeUJ5AfrSaXt5B4BYh3D1x4ADhWrz2Zap2l1ZodwqE9UkxVLM31ucuML8bfs-knG7WdaQ85vUhoYAQ&sig=AOD64_1NWlzXHPTXH-MZeQecc8fU79T3ng&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D193651405587%26utm_campaign%3D23390833118%26utm_content%3D789431127984%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23390833118%26gclid%3DEAIaIQobChMIr8282JCylAMVmAR3BB355gWSEAEYASAAEgIoMPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXEAojYgBGkYbruVhl5YQm12HtAh3Hh2v1-uooFxbVdKskqiC_Ho9L0_6fflOcGm0mxiXd1xk8o8Jup4DvXbNeCkw4U9ogJSmdcUIUGUNg32nmBxdh9CNqJuLN8wS9pGQgxLvRqi91K0fPDkMI3Sf9RmsacVwyXTajmZ6CHTCbrQ_D8THUbqzDWRWMybmL3PtRyyHcZYWK1Quc_KHP_vmQ-IZF8dgnNGTsm7Kfi7PR8nTCiSQ6C0nb8S4rp02YDxsSFeiLeQ21TZTuE-4haMT0Ruw4G9KlP_8sRXkwAekxG9n-1Z_mN1CDSbRbOfYgggBolT52TM9Jn4C7lQdbPBCnF9k731BoxeH8cSzdmlNw5k26-4ywVcPNZ2K3Idsp89DtbYPnDDN-iCbKpiP_oHa8-QJKUTptLK9hjl7LaK8C0ingSzvcB1Zz1xmg1qIebKX_WMgmhkWD3wqBWhAyGsZI57xfXJfX06anDpBsbc4Z8urukk2l5DcZgsT6L1vo7_K4Pdky7_LUtq7sEtW0V-W11Eo9a_wEU9sU5xqwRCc1qeTpI1pGkaJCeOyngnZsHnMmq0C21JBCdWzWfNFfsP01gvl_cLTNvCUBNG6l98kN6hX0qWuRv6JDp-yU1EYlOspO83nxzN8IzlDf01FB8fDBgpf3IQkCFvWdX7b7xq2_3fm4iemOpgjqeBaTghevp70cbsCD0Lefo1xQZwMK_BL45qJ0QBRVQs0TWZY7gNFmhXNl9Ch70hh83SaW1Sjuh9tcvlFAtJeQ0aAHbcPc4x0Bl-NApgO6pRamMOlQrnts6PhQYSCcD3P3i4MkWiLzd0lSk0KrBm7upRcAu44rkSzudL_5Pyqn634jMBjxVljRk0iN6OAFQ05WtGxpQ2SiQj81mA1RHj-5MHx82SvWy4Vo8FnN5JPu7mFHf4RofK4zH27Rj1OSWD1rcSGWdNwh7iKvilN4DibFfRL6vNGhAgs3ARjLc9jCM9cjVBCdlPNCE5gvLnAc6oSgiqGc02idjY0zWeZeDYuV9nP1o8VsDX7-wzZrJ6x8w27i0EZh7vqm1vpXpKFuA7JaFZpVMJaDSlMIPC3xu-30xwHRTGAYfZvR84GPa3iQGLETwKfZf_sLsCNl5w0RRI61kcnl9N_rCYepQZa40_pO14JhM_NTlYaXDw8Htb3kcV4GfZnSpsnT3acEpareZep5HikuIw5-W6ceu1w9k7uaVC8C6A-CzhPZ3X0QO1WfezW3qsw-v0ZM_kdGqUdFS0hOzufj3fFVciOo81rxhXrub7RZ4xLv2KxvHlX2YJbSbDtOWC9uyCWp5WtEg87_kGSvRg8A2h0DryVKHcvvV9qIkVmVdyujklElpYRT_On5htkMyIDXGLLD6DM8FtDRQ2xqifJps3FLBoK_hSgd2AkFwJ33HjQcPCUxDn6uCdex3T15OdZjSa4H2GNMFlRUIpEP75vkoxIXmROGRdoaQvPXlIIkIhxDd5sHyJ3WQWmVRWGXLQLx4Zf8yM1p1IJc1b9_vBX6zPk9C6FBJbuKNgHKgdBTzNtdG8IE5tbWpwX-zfoam9n2iGnGDW0JKvNxGC1DITCemf4Y5kVusW9vtVQGCJZQt3s-MBdvzJt_cUd5NjhfKcb21UWoLY8nfNGUAKuDEyCfQp-ZnQQ67LORfcUN2Rd1AJijP1kjAMlbjyeBmwESyQgYrJCKjGzWtrTPiGEskNxX26zeNmOcpzv8NvT2EqSUsNAkgJaF9CgX0foH3XTpF1JAPHkn2Zw0TDCZwwBxKGtuLRzIYkDP1t8OnlDhhPPGFPHXHmVUo-jVs3qikZh4UtqyTBZQ5o9_bfnh38DHjZ2ZJRbG4IdbjcHg1MOMNQQVmEraVPcLE9gv0mDkUM6uVLja-2olaAfpJmyPcmFY3a6xqeJOHUeYmYzHb4jcHS2ojYGgroDUnxoOOI4kh7IKvyx0sS2glPhQ2mqwBBX6oI_VD1UnMb9XLuUKWv4kcwL0mTHOapa5pJs3BtgsuonDz7PgvmL3acegdYY0mhpqis1IpX-YmTY3GPyjRwXzLO_hPhEgR41B26PGU4sDgyYpNaopqbuNrLf75cZ-GbdPXoUxeVL64LNPjvP26HROFCXilDEOJv_NjTjuRBevY8HEdeNmv4pw6PWB9Z3jCSQiqhYJfySV_RuXffYOVFG-S9cfTZ8RRgE_1I8WJwmvQc19AzPKNoSKd6DN62ZdyaH4N2M7p3X6Mgf6JpC77vM0s5X4AI6IU9mOnsIrEu_z65VEZbcQx9JsQhSd7xevii6PsXHd-WVrbSirumaRT_bsdvAH5zk0jorVL1juFnQP-L1t1sCSPk6OFjNoVBGeoQZx9xpRG9bC3o5guUQSI06UXxgxvsKEG6w&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQSn3vUTWROLyfJ2YtcArBuN5rqbicLIWV4Lv1sFbC8-taPC1_jjs25WslqDRoSBxEV-4izRioI37KPSgLLahH_Dr7FgQ)

The **unifdef** utility selectively processes conditional **[cpp](https://linux.die.net/man/1/cpp)** (1) directives. It removes from a file both the directives and any additional text that they specify should be removed, while otherwise leaving the file alone.

The **unifdef** utility acts on **#if** , **#ifdef** , **#ifndef** , **#elif** , **#else** , and **#endif** lines, and it understands only the commonly-used subset of the expression syntax for **#if** and **#elif** lines. It handles integer values of symbols defined on the command line, the **defined** () operator applied to symbols defined or undefined on the command line, the operators **!** , **<** , **>** , **<=** , **>=** , **==** , **!=** , **&&** , **||** , and parenthesized expressions. Anything that it does not understand is passed through unharmed. It only processes **#ifdef** and **#ifndef** directives if the symbol is specified on the command line, otherwise they are also passed through unchanged. By default, it ignores **#if** and **#elif** lines with constant expressions, or they may be processed by specifying the **-k** flag on the command line.

The **unifdef** utility also understands just enough about C to know when one of the directives is inactive because it is inside a comment, or affected by a backslash-continued line. It spots unusually-formatted preprocessor directives and knows when the layout is too odd to handle.

A script called **unifdefall** can be used to remove all conditional **[cpp](https://linux.die.net/man/1/cpp)** (1) directives from a file. It uses **unifdef -s** and **cpp -dM** to get lists of all the controlling symbols and their definitions (or lack thereof), then invokes **unifdef** with appropriate arguments to process the file.

Available options:

```
-D  sym [= val ]
```

: 
  Specify that a symbol is defined, and optionally specify what value to give it for the purpose of handling **#if** and **#elif** directives.
  
  **-U** *sym*  
  Specify that a symbol is undefined. If the same symbol appears in more than one argument, the last occurrence dominates.
  
  **-c** ' If the **-c** flag is specified, then the operation of **unifdef** is complemented, i.e., the lines that would have been removed or blanked are retained and vice versa.
  
  **-d** ' Turn on printing of degugging messages.
  
  **-e** ' Because **unifdef** processes its input one line at a time, it cannot remove preprocessor directives that span more than one line. The most common example of this is a directive with a multi-line comment hanging off its right hand end. By default, if **unifdef** has to process such a directive, it will complain that the line is too obfuscated. The **-e** option changes the behaviour so that, where possible, such lines are left unprocessed instead of reporting an error.
  
  **-k** ' Process **#if** and **#elif** lines with constant expressions. By default, sections controlled by such lines are passed through unchanged because they typically start ''#if 0'' and are used as a kind of comment to sketch out future or past development. It would be rude to strip them out, just as it would be for normal comments.
  
  **-l** ' Replace removed lines with blank lines instead of deleting them.
  
  **-n** ' Add #line directives to the output following any deleted lines, so that errors produced when compiling the output file correspond to line numbers in the input file.
  
  **-s** ' Instead of processing the input file as usual, this option causes **unifdef** to produce a list of symbols that appear in expressions that **unifdef** understands. It is useful in conjunction with the **-dM** option of **[cpp](https://linux.die.net/man/1/cpp)** (1) for creating **unifdef** command lines.
  
  **-t** ' Disables parsing for C comments and line continuations, which is useful for plain text.
  
  **-iD** *sym* [= *val* ] **  
  -iU** *sym*  
  Ignore **#ifdef** s. If your C code uses **#ifdef** s to delimit non-C lines, such as comments or code which is under construction, then you must tell **unifdef** which symbols are used for that purpose so that it will not try to parse comments and line continuations inside those **#ifdef** s. One specifies ignored symbols with **-iD** *sym* [  
  = *val* ] and **-iU** *sym* similar to **-D** *sym* [= *val* ] and **-U** *sym* above.
  
  **-I** *path*  
  Specifies to **unifdefall** an additional place to look for **#include** files. This option is ignored by **unifdef** for compatibility with **[cpp](https://linux.die.net/man/1/cpp)** (1) and to simplify the implementation of **unifdefall** .
  
  The **unifdef** utility copies its output to *stdout* and will take its input from *stdin* if no *file* argument is given.
  
  The **unifdef** utility works nicely with the **-D** *sym* option of **[diff](https://linux.die.net/man/1/diff)** (1).
  
  ## Exit Status

The **unifdef** utility exits 0 if the output is an exact copy of the input, 1 if not, and 2 if in trouble.

## Diagnostics

Too many levels of nesting.

Inappropriate **#elif** , **#else** or **#endif** .

Obfuscated preprocessor control line.

Premature EOF (with the line number of the most recent unterminated **#if** ).

EOF in comment.

## See Also

**[cpp](https://linux.die.net/man/1/cpp)** (1), **[diff](https://linux.die.net/man/1/diff)** (1)

## History

The **unifdef** command appeared in 4.3BSD. ANSI C support was added in FreeBSD 4.7.

## Bugs

Expression evaluation is very limited.

Preprocessor control lines split across more than one physical line (because of comments or backslash-newline) cannot be handled in every situation.

Trigraphs are not recognized.

There is no support for symbols with different definitions at different points in the source file.

The text-mode and ignore functionality does not correspond to modern **[cpp](https://linux.die.net/man/1/cpp)** (1) behaviour.

BSD September 24, 2002 BSD

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CWvxuiUMCarS0OL3tjeYPg6fC-A-x946BhwGSsvDFpxUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3gFP0HHIBlB12KPNzZUv5KwmdxLNz36_rEw0hTgVYraIw2Xn_5oEI-ypl5PVtZdsofpBdwgnQOxe6elT_f5A77yIvm-w_h3c2zkAzk_ugqxZHKMrw1lYl6oVdM9dXPxwCeYVKCpn9P5obVl4tW9XPMfv9oQRoIAx9fl1PBDhNp44yeH69Pt6LklYDNYRvt3vkz5-HjcLoGXy3k6FXshXx8zousxIE15QjhEG0VKrZQHaBhcx18l7mWVZoBrj7BN2uR9xZVn25Tera-E4T4ychQL0ern4YxkxyKcfIlgIK1jABIbc_Y7VBYgF8Oj3l1egBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlisir3YkLKUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwjDoL3YkLKUAxW9dsMGHYOTEP_wDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgo5MjQ2NDQ1NjQ0UAa6FwI4AaoYFwkAAAAA2GcAQRIKOTI0NjQ0NTY0NBgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9Jy92JCylAMVvXbDBh2DkxD_EAEYASAAEgINyvD_BwE&num=1&cid=CAQS0gEABaugfUGNFMI1kETUgIjj4gPoZhMnYVqVS_cS18VLB4oivS2JnW3rCtcjV9SX5P5Z23mT8C4gndl0woVQ3t9GNGnWM6BQzx1fj0Pm-NcqUCbFYLm6jEJbxT78hkDzFGUDE7pUU3ax84KrEupo87vvriuiCz9q4RusbMfDKBPI7-GlhVMy69kaTyEyQ9VHGkwZ3pwRsgGy1Pj76maC1s8to7PqKWbfU4x04nfiWnGSPjEBMe1W3WB6eCChiQviM34PBZRucR0NcqxylyHOg-h9DwwYAQ&sig=AOD64_3bIfKEmjtbggYC_UWAhw5uuai4Ow&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D194647125510%26utm_campaign%3D23404082288%26utm_content%3D790099193986%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23404082288%26gclid%3DEAIaIQobChMI9Jy92JCylAMVvXbDBh2DkxD_EAEYASAAEgINyvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVNvUYJ16FC2qHUdddsOHfSGdPr9jljU4VXbO85a9zxAsbNI93WvW9iG5pHVG00ACerWtGEsiAq2mn6-3VekaEkXd9Ix2RUAhpkcrNUYhiBZKoA97KsOkQDyZoZv27Y9QrlC_6hfpp_Rh_lB4Fe3V8T1f8qbC7w23eFgwI7qoh9W7mHido7Yib34A9TCQrXar3FMUM-ey3yN6hqtKdnOseCk6EYyz3T0NoQuYTpkDaPW9y3etkruQJFRLax8ca7Yntoh-w96usT-NcXSA15zk2Iqy4E7LpsbnA2VVTLJxwkXJxFoY_JFQSxmSWuVqJuXDjZpHOxaEjV0D7VxETomKmdUNOEgLAx-cboiKHUDXl4hYfUasdtqoF6PQiagImnl9dyBwzPAiTy2LIYWTaC54HD-aXf-6eLV0rGbtT8jhlEGjhcRE1DPWohDbKcGHrXQd0QriRk0G8Awyv5vemLn4UqnIiYQj05R6Hf24zdYCkT-yorDd-vb3Z-Jkcn-t70uDojjYUP2w1uC1zg1r1GVOho93VQcG1BN4-89MERJjpcW12AMxkkUQWU2WWpQpYI5xQx_fwd4iIzA4KORL6yRClgad5wt0kU1g2KeW1tkSLE2FiH_moAPEzyUrEryOxG_zkfhNc17MVO5xAcYhLV75HccbthS0sAFLnyhDumGdo9KWsTKD_mXijrWTmq-hKYI7XNjZoVXmeMvrHgRpujjQMhXfaigr-sj5dMZQASI1zO-ibVE-5oTXAG9oMvolGGHGXzSGsQ-KGVY2T7gRX8TcSNoIadhrVxDht5j9Anc5ZM3UxEbXKXwi8trmGie2yi_IQFPDgsc-ufcnh-bMPPu-aiqt-Jn_-ODJ_5nInoFoY0s1pwAk7WRgvRv4TLPUIC-VlPJDtn50ng9sneN39r-qRdIrxn5dkgjvuoyO8wjEkBbA_0Wa-Iljk-AugS2lofmjYuc3Nz_RwpJDxwfm-g8P-97zYsLxW2RsVf4a_rTIXR8qMb1kH6lutwKSA3W-yNncHd0QKEPq6OoaZBD0nnprBkIM3kYu2agxgg5B3B_XZIpB62yI5yUVVvPzx9LCsl3Jb9p1fFuiioed-ZmP_a28cWqQ0xn8_sQWZAh5egXZ-e0JWbYRJ0XCoSLFTWvlCZ78mbbecdFwnv7ZEiFLcmONpIUxDui6sVvV8W6pwcnMimqHDl5MwBpGl76MAwzhxn7JsmCdkrSe8mkv_Hi8dpbVA7hTKlkbkNoxVNPNPhCI0h42NrpRgWwlArA1dPGSudYbnPQ5TTU7g7D5JR6xCN0SGkDM9L1MsUxhlXxFnFYtwuSeYlEjuxzoB0yiN0cnUqtO8e4_nEaYrjsl_eQ9Y1I8aUwGZ-GWVqHeMY92fzpO5wF4aQgaKACf94zdxHh5xcMjeLqOjWeSrFJ646O-mgq6kRG-Rg_olf6BSdx1IBHdQ0rVTWXDlJm_JySqVzufaqPSZq9vmkEcnRhgVRyE7kCqqyuftVqrtwFYqGptiRNcnl8RF45maZ4tDewFhIQ6XIkAmd41yQq2ENznKRRfwvqXVlRs_HMR8W6F_2HjQbMxdFSoTOxt2eJeSypfpjR90THlLO__ACH5lg_hQY1DTSqcEVczGq6kQPqlK_wS19PvF87IGLFpsE6eRi_s7tu53kPD0o1z5yANwWxEpRELIiA_PlPiKWGRUWaH-_gkbaGlxWYAyxyECHC0RjpfViAAIakkzFtrN4xPvX4I4SnEzGnS1ZGgkkcjijFqstS7hY6HKshRyxNmQQpq676OtFyno12NRm_i5bpAIN4MwAADmLXzLRG85tzWZm2b2yXmBQv6E_HAmqPBaPkUR5awOzfdyK_t_NPz70htbc-kFJ66DBM3t108RT3FVTwgUdm94FDYzCeBLzC-rcfObDoRgpJ1iK_N7A5EYRojRQKHzNC0CEcC_7CZXhEGj8RqxRJxtMjnytKK66Mcd3fwJTnRgkYPZeieFJHRYyZC8T9WAkpKr39on6IM2Zze2EZKSL37FuJDiqMPUoiQTuJD4n5eB9uqiuWuAau2bOkY7iUEvw2XNUgjnFW1jNK2J8Y699KgKmJWiAb4Jf1f5nr90jyHdk_hxvzzZsjULYNL6e1w0Jy1hCNfXkJKT88f0UOLeHl1baSJuZxTMaSwC5y3jlPgJq0du-VoRpl8X5VtdM3v-fKM4TYWF49rG2DR08nI-RVaMeWypGdn6Ys0xMXCBqPBqQBOTEXlnQSDY1aQeLKKja6FuxbpSQMZLMtvajkyFRykmZAB8BaSxVEXHWdI_a2Fwc2eGPmuxnXpiTDMUhlyszl63rlekNf-C14VRsvo4Mq40ttovD_Jyl0Dr2sUElJUrT8AL3T9lXnIHF6dUx_lmE0RsY4A&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQZot7UjUswR-A2vWWDKtFdaCaOpBvp-zSMxhV6l-P6yL6CmeVQB7cJCFkXVB7NHEdEaufKBX7JUzCkzr5uLKX7tsE2vQ)