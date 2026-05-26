---
title: rlwrap(1) - Linux man page
source: "https://linux.die.net/man/1/rlwrap"
---

# rlwrap(1) - Linux man page

## Name

rlwrap -

## Synopsis

**rlwrap** *[rlwrap-options] command* ...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4158009350292974615)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CvC9ZehUCaoD6N8iijeYPrZnNiQjS8rGEhwHk_LPZ9hQKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3QFP0CHaJAywF42i61savPf0yAXFvV4ps3j7H7racX0FT8xQNDg-DDXE6DqhSbR--ikg4fEqit2twszZ3D5Hwy-iDK-h00AqXIgaMk5gTe-_ak-udGSeWwtDN7nPgVfUr_xllM3Moyy43N5iNiC3Bhasd-P2cIQmpNItrgAzM7KnAcPlXZj5olPy8UF6gLVAX89u72KAVBUvmZmyTXz9Dxpup8tqHBwk31SoyzoigJ2qg2HakK8FAAD4OsjvCZq2GWTkSqz9dQjfqcIzAb7w56QVZn5Mf5vsKWtk4l9nycAE-KLq-sgFiAWJ7viXV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WP-Fi-LksZQDsQn9zftNcgKktoAKAZgLAcgLAaIMPmIZChdjb20uYW1vbWVkaWEubXVzY2xlbWF0ZWoZChdjb20uYW1vbWVkaWEubWFkbXVzY2xlc3gBiAEBkAEBqg0CSlDIDQHqDRMIuaKL4uSxlAMVSFHDBh2tTDOB8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAACJ8EASCjE4NjI3Nzk2NDIYAbIYCRICi08YAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIgJ-L4uSxlAMVSFHDBh2tTDOBEAEYASAAEgLBSfD_BwE&num=1&cid=CAQS5QEABaugfZZCVzAtF32_fVWxKqJdQZ3h9EzkDZZiV5Ls-5rPDGwbObBZV_G73WuNtJ6tvKaVPdKSo0TYGLhYaOzERwG_EoQFjUVlnjB7iH3GtCH6rZazwrcMdIdq9Nvz_RAY8e-Fsai5r2RS5B6ag4UMwGqn_QkYalrH758GAi_0rb2nC-bZSLxK9F0YpswJroRVOTQ4_2j_8QDSTuQJnMKplrjWbhxlk44wTI_GIrQLSHoq403zarJ7oJgqslXZ8NlNWChrrJSX6CkxpDtIe05VHKu6n9wOKWJh_54rhcXCQBaGtm0HGAE&sig=AOD64_0rXkRGY3fMk3xAwfrUH5tKziHk8w&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-no-alco/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191383638392%26utm_campaign%3D23404099337%26utm_content%3D790181083568%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(no_alco)_tm1(alco)_tm2(general)%26utm_adname%3DsokovitaCLV3_v2_cYM_dRA_pic_MM_tm1(alco)_tm2(general)_len_p(google)_aMs_gM_336x280_03-11-25%26gad_source%3D5%26gad_campaignid%3D23404099337%26gclid%3DEAIaIQobChMIgJ-L4uSxlAMVSFHDBh2tTDOBEAEYASAAEgLBSfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWwkybbiOlyaRWSzT1WaML-U1LiCWJgbc-QWfxcQZ54DWKhSXnnXAE3_8rFmn_ArLiQQJR5hFwWwvBkNfnNqbKzMTt0izh2Bt_6F5WncmDZxLEXbaTbp1aaUSX46au1UNx5MfPtsl6Y0gfQXg-3OmwqFjVMKHV7j5T_b66VhhKAg1MmtsJFpVuIQqQYPPJnc4loXDrHYVey8-_Ht_mtup8wjqVHS_736qLNFI3uHsVG30gRwSp2TrWk9iRKQugHH1AdBRbFVDIHSbyM0lLLvILsvx3f9DIOShhoqivpSBzMr9iiYlmXCD1DbmnZ0altun670Ea3HE6PQvy0TxQANgpnbyWM7rB2C8wKehYGwbEODlJXJGaSCoz65uSxm3VzUzlnJQFHPF1bOzZLnrywy_l_c2ktIzfGzx5cVdwhsBoEUpmUd91S37wIFp_Dt7wI-seWzovFuHvj3MVDOd6aNnFPgoa4Hjb4sskYHsvZPPgdcBSv6dWR9jXG1_fmOIi07cUtY_OSefOxfuM0i3pYKhHhIHNvX-EZP_jdBbp2mK4N0SLXhBFPnOjE1xeMDC0oTeFSVzLGFK3cjEA_3VSYZ_WMuY9nowSukxiKsPORYSQ6HF24mHj631u1v02efufcMHZiSZno9SCuLSJUpUgUqsS3TiczcwEZ9n5wDlhQI_GUNpMUdY-kRYxZFtuxJeOAWrmhoW6hOuCAE3D_9gc2S-bciAYXsUq5Ix8N3MEJvMbi2609Xw5PuZ44nwHkMZn_5NEN18iVFve0WngB79pKLuLz3ofaB169WYfNsy4PAz6wQGm6quwe3uRb0lqV4Oforv7-SvEnxqwJx6o2aCylo4fwMMo5urplpcsNrKSIIukF1XH0HtgheUs9F7TKB8w4vblhZGva9sxtMguJZQ0aXM7xTZBpoCCn8jUrx7wgeTEchergeogL_DxaOlNNonGxloHA40VbrC7DFDhSAYd7W7xKUNajhCRvou7-4rRQATeUV1dv4BPoxpzTpRCdf_rtrZnWShrPCbUlERy34IRXOdW5VH0UE9XLmNFdGyTMNONqrmc0Bx4ZXnOo__fm1VAj4DBzy2DBY_nE9o-KrkpFXFslTdNcHypoIX_sEkkIjj0At_LlTZFeevEhJpDM5oFz4APK-gclW3cN2MYRxzv2pc6WXkeYY-qzstjPsrNI21t10YV4iv_zNtfG4bYwu-f7CKWLWsoG1kF_sFuSWwGmoqhSvs7Ty58g9MzriXbd2jwpzTNdFACQMy-0rVunkweX1JYNITQBbpJ2w-ud5E1-dk_CxTRS5KJ9VTXpwYl4wOD_bSRRO_J3k7e6u5DjKAsytgvL_JppGMYrF7ejhwKR4QUTJ_qDwk5znD2VILAj3c4FbCGASoKU3OAQec30Fv1GZecZZCSQUxBS9PNEsXDHwYTMb3S1WWBjf7IyRckdtcsMfDajmTh85DhIYwZN1DGPSHqcWfNdcJG4ZeH47U2fIM2UmPHHSlxRrH1NLkaFn7Oy4dUyEu1V6HAHcoy7SBSjoAaoIrtaR1GHld8KatTkAg50OJ-qYYS0OEHU9jwaA85IiPQ-skGTJWz6hmFKotlyWaRb_UoOLhhGRggdn4mLBTMwZaxzBIgTzW7KhiEUSxgHg5uHgliz4wRVjF2aKTodJK-I8UfyMuHivRBIme7fgMBza4cZyns9ID-Ir7vuvZ-s5dETg5BWWSLVtCklxpQYRdNzyrcCCn4bqVUv2gdaDZ0YO-dZZWj9Esb8WQRuNfoRnGrvlYtssVq7sN0c2YMXXaPcRIRPElqaxOXe-IoOsKV8erGJzqdmjHaz8TEV1OC7GtN11991QBqRCNZm8uj6G28PlDPCyHT6k7w-QF1GhhLHQX5YMwD5oSnqfjqt8KgLv_mlRVkb3C0Yxv_e4F3moxW70nD3GNT4pGhjQIETbT-X3-OGVNAa9VvAAfxKBT9YEgszQNsRV5OzYQ6IW980l6j7O-cCMTHFiAbebjrIMP7Bxk-8QRs54VR7D0Vc1VNkZwAfvx4TsWhbLmLH53bFu499_tT5A0GPudb1hdP1jAfa_fQtkwBC7yTGXoUkQgNb12KTZvcxhkE6sUDVxisPMy_cIIdA_VgpgxbfRBH4hCPVPM-PSrFbpCmu_N4F1vTHd2efgOD0FIJEakRkjuuwOjghRZr0NVt_X-2fYzLtFUsWXbq7zb4W6Eg-vT5FMeTPnP1JWMJn3tl6L-lf_r7Klu0lnh25KRe_KUPGHoDVsXCWJYP2ww2L4m8Ai0YjKgoif0UkIuuxXrZ9O4hA1coC0t_Ir5QAPy-Yisq-4rPQgBYZsf6dyTBySW-X3dcsVyehwTu3LDFN6xYQh6hAs05OpDCPhRAIW-soQvmQqizx7WxusQBtmoLJPUiwd2U5FaZaNlTE7pt3yIyc0m3LHk6bVBs5cXR9yBwC_rTPKW2Aztww1OFrpi7rQfdEnLnyW2DZjHkY3CoUGOnFEEJQ3zjwa1Xfx_wLYE8vieFyl4WA7S7TVMwcwYbRtbNEAFnl2QjokgciF_ieDa32KOGnUOO00C9Dqzoe7IcUPNA99GFvKrUelllKx1ady2uSJA8yh8OgVk1T0EBhQjmzuCnn1BG3iAyilyAbjimcYQDcYRKYDaUBK_0vwzenTETYx5k2q-0j36NkltrWBi-W03awXZyN6Yv-jV-wliEyLg129HHGtwrj-YDedPR21OXAEjVemAASw9WpskT64TtD1mZNKfXzDdAs5V0x_lnofUU0KUM2NyPeHOQGZzELfx5T9H_9k3hPG1qGcz5ueTK92CQxz4GNk6yySqtJwb02gBmM6NzIsfY&opi=122715837) **rlwrap** runs the specified *command* , intercepting user input in order to provide **readline** 's line editing, persistent history and completion.

**rlwrap** tries to be completely transparent - you (or your shell) shouldn't notice any difference between **command** and **rlwrap command** - except the added readline functionality, of course. This should even hold true when you are re-directing, piping and sending signals from and to *command* , or when *command* manipulates its terminal settings.

There are many options to add (programmable) completion, handle multi-line input, colour and re-write prompts. If you don't need them (and you probably don't), you can skip the rest of this manpage.

## Options

**-a, --always-readline [ *<password_prompt>* ]**
: 
  Always remain in "readline mode", regardless of *command* 's terminal settings. Use this option if you want to use **rlwrap** with *command* s that already use readline. **NB** : With this option, rlwrap will echo (and save) passwords, unless you give *command* 's password prompt as an argument. The argument is optional; if given, it has to without an intervening space.
  
  On a linux machine you can use the **-N** ( **--no-children** ) option to prevent the wrapping of pagers and editors called from *command* ; this should make them
  
  much more usable
  
  Many commands that need **--always-readline** may also need **-t dumb** to prevent terminal control sequences from confusing **rlwrap** (although this will annoy the above-mentioned pagers and editors)

**-A, --ansi-colour-aware**
: Prompts that use colour will confuse rlwrap, especially at the end of long input lines. This option will make rlwrap better behaved in such cases. If the prompt contains anything fancier than ANSI colour codes, this option may actually make things worse.

**, -b --break-chars**
: Consider the specified characters word-breaking (whitespace is always word-breaking). This determines what is considered a "word", both when completing and when building a completion word list from files specified by **-f** options following (not preceding!) it. Default list (){}[],+-=&^%$#@"";|\ Unless -c is specified, / and . (period) are included in the default list.

**-c, --complete-filenames**
: Complete filenames (filename completion is always case-sensitive, even with the -i option) When doing this, rlwrap keeps track *command* 's working directory is.

**-C, --command-name *<command_name>|<N>***
: Use *command_name* instead of *command* to determine the names of history and completion files, and to initialise readline (as specified in ~/.inputrc). A numeric argument N > 0 means: use the Nth argument counting backwards from the end of the argument list

**-D, --history-no-dupes *n***
: How agressively to weed out duplicate entries from the input history. If *n* = **0** , all inputs are kept in the history list, if *n* = **1** (this is the default) consecutive duplicates are dropped from the list, while *n* = **2** will make **rlwrap** drop all previous occurrences of the current input from the list.

**-f, --file *file***
: Split *file* into words and add them to the completion word list. This option can be given more than once, and *adds* to the default completion list in $RLWRAP_HOME or /usr/share/rlwrap/completions.

**-g, --forget-matching *regexp***
: Forget (i.e. drop from history list) all input lines that match the POSIX 1003.2 regular expression *regexp* . The match is always case-insensitive. *regexp* may be an ordinary string. For more about regular expressions, see ***regex (7)***

**-h, --help**
: Print a short help message.

**-H, --history-filename**
: Read command history from *file* (and write it back there if --histsize >= 0)

**-i, --case-insensitive**
: Ignore case when completing (filename completion remains case-sensitive). This option has to come before any -f options.

**-I, --pass-sigint-as-sigterm**
: Send a TERM signal to *command* when an INT is received (e.g. when you press CTRL-C).

**-l, --logfile *file***
: When in readline mode, append *command* 's output (including echo'ed user input) to *file* (creating *file* when it doesn't exist).

**-n, --no-warnings**
: Don't print warnings.

**-N, --no-children**
: (linux only) Don't rlwrap *command* 's children: whenever **rlwrap** notices that *command* is waiting for one of its children, it switches to direct mode, handing down all keypresses immediately. With this option commands that need --always-readline can call editors and pagers and still be usable.

**-m, --multi-line [ *<newline_substitute>* ]**
: Enable multi-line input using a "newline substitute" character sequence (" \ ", [space-backslash-space] by default). Newline substitutes are translated to newlines before sending the input to *command* . With this option, you can call an external editor $RLWRAP_EDITOR on the (expanded) current input with the *rlwrap_call_editor* key (CTRL-^ by default) The argument is optional; if given, it has to without an intervening space.

**-o, --one-shot**
: Send an EOF to *command* after accepting the first line of input

**-O, --only-cook *regexp***
: Only ever "cook" prompts that match *regexp*

**-p, --prompt-colour [ *<colour_name>|<Colour_name>|<colour_spec>* ]**
: Use one of the colour names *black, red, green, yellow, blue, cyan, purple (=magenta)* or *white* , or an ANSI-conformant <colour_spec> to colour any prompt displayed by *command* . An uppercase colour name ( *Yellow* or *YELLOW* ) gives a bold prompt. Prompts that already contain (colour) escape sequences or one of the readline "ignore markers" (ASCII 0x01 and 0x02) are not coloured. This option implies --ansi-colour-aware. *<colour spec>* has the form <attr>;<fg>[;<bg>] Example: -p'1;31' will give a bold red prompt on the current background (this is the default when no argument is given). Google for 'ANSI color' to learn more about colour codes. The argument is optional; if given, it has to without an intervening space.

**-P, --pre-given *text***
: Start **rlwrap** with *text* in its edit buffer (this will automatically set the --always-readline option).

**-q, --quote-characters *<list_of_characters>***
: Assume that the given characters act as quotes, e.g. when matching parentheses. Take care to escape the list properly for your shell (example: -q "\"'", which happens to be the default, or -q "\"" which will be better for Lisp users)

**-r, --remember**
: Put all words seen on in- and output on the completion list.

**-R, --renice**
: Make **rlwrap** nicer than *command* (cf ***nice (1)*** ). This may prevent **rlwrap** from interrupting *command* to display a prompt when *command* is still "thinking" about what to output next.

**-s, --histsize *<N>***
: Limit the history list to N entries, truncating the history file (default: 300). A negative size -N means the same as N, but treats the history file as read-only.

**-S, --substitute-prompt *<prompt>***
: Substitute the specified prompt for *command* 's own prompt. Mainly useful when *command* doesn't have a prompt.

**-t, --set-term-name *<name>***
: Set *command* 's TERM to *<name>* . Programs that confuse **rlwrap** with fancy screen control codes can sometimes be tamed by specifying **-t dumb**

**-v, --version**
: Print rlwrap version.

**-w, --wait-before-prompt *<timeout>***
: In order to determine if *command* 's last output is a prompt, **rlwrap** waits *timeout* millisecs after receiving it. Only when no more output has arrived, it is cooked (coloured, filtered and/or replaced by a substitute prompt) and displayed as a prompt. Before this the prompt is displayed "uncooked". Most users won't notice, but heavy cookers can prepend the timeout with a minus sign, making rlwrap hold back the prompt until it has been cooked ("patient mode"). This will prevent flashing of the prompt, but it will also interfere with long output lines and make switches from direct to readline mode less reliable. Default timeout: 40 ms

**-z, --filter**
: 
  Use a filter to change **rlwrap** 's behaviour. A filter can be used to keep certain input out of the history, to change the prompt, to implement simple macros or programmable completion.. **rlwrap** comes with a special **perl** module (cf. *****RlwrapFilter** (3pm)*** ) for easy filter writing. A number of example filters are installed in the directory /usr/share/rlwrap/filters. "rlwrap -z *<filter>* " displays information about a filter, "rlwrap -z listing" lists all currently installed filters. If *<filter>* needs arguments, you should quote the whole filter command line:
  
  ```
  rlwrap -z 'filter args' command
  ```
  
  If this command line contains shell metacharacters, **rlwrap** passes it to the system shell for parsing.

## Examples

Run **nc** (netcat) with command-line editing and history
: **rlwrap nc**

Wrap **smbclient** (which uses readline itself), keep passwords out of the history and don't wrap commands launched from smbclient (like **more** )
: **rlwrap -aPassword: -N smbclient //PEANUT/C**

Wrap **gauche** (a Scheme interpreter) with a bold blue prompt, enable mult-line editing and don't consider single quotes as quotes (so that the parentheses in (print 'q) match)
: **rlwrap -pBlue -m -q'"' gosh**

Get a list of all currently installed filters
: **rlwrap -z listing**

Get help for the filter **pipeto**
: **rlwrap -z pipeto**

Wrap **sqlite3** , use the **pipeto** filter to be able to pipe the output of SQL commands through **grep** and/or **less** , complete (case-insensitively) on the SQL keywords in 'sql_words'
: **rlwrap -a -z pipeto -i -f sql_words sqlite3 contacts.db**

In a shell script, use **rlwrap** in 'one-shot' mode as a replacement for **read**
: **order='rlwrap -S 'Your pizza? '-H past_orders -P Margherita -o cat'**

## Direct Mode and Readline Mode

Most simple console commands put your terminal either in "cooked" or in "raw" mode. In cooked mode the terminal will wait until you press the ENTER key before handing the entire line to the program, in raw mode every key you press is handed down immediately. In cooked mode you generally can use the backspace key, but not the arrow keys, to edit your input. Most simple console commands use cooked mode whenever they want whole input lines, and raw mode when they want single keypresses. More sophisticated commands tend to use raw mode all the time; they may sometimes be rlwrappable with the **-a** (and **-N** ) options.

When you **rlwrap** *command* , **rlwrap** will run it a in a separate session, with its own "pseudo-terminal" (pty), and monitor this pty to see whether the pty is in raw mode or in cooked mode. In the first case, **rlwrap** will copy all input and output directly between *command* and your terminal ("direct mode"). In the second case, **rlwrap** will use readline to edit your input ("readline mode"), and monitor **command** 's output - every last line that doesn't end with a newline is a potential prompt. How it handles such a candidate prompt depends on its being in "patient" or "impatient" mode:

## Patient and Impatient Mode

If *command* writes a lot of output, it tends to be written (and read) in "chunks". Not all chunks will end with a newline, and we need to distinguish their last lines from real prompts, especially if we want to re-write ("cook") prompts. **rlwrap** solves this (almost) by waiting a little, to see if there is more to come. "A little" is 40 msec by default, but this can be changed with the **-w** option. Normally **rlwrap** writes the suspected prompt as soon as it is received, replacing it with a "cooked" version afer the wait time. This is called "impatient" mode. If you don't like the flashing effect (which will only occur when you "cook" the prompt heavily) you can put **rlwrap** in "patient mode" by specifying a negative value with **-w** (e.g. -w -40). Rlwrap will then hold back the prompt and only print if after cooking.

## Cooking Prompts

If and when **rlwrap** decides that it has a prompt, it will perform a number of actions on it, depending on the given options: filtering ( **-z** ), substituting ( **-S** ) and colouring ( **-p** ), in this order. The resulting "cooked" prompt is then printed (after erasing the "raw" prompt, if necessary)

## Special Keys

**Control + O**
: Accept the current line, but don't put it in the history list. This action has a **readline** command name *rlwrap-accept-line-and-forget*

**Control + ^**
: Use an external editor to edit the current input (this will only work if the -m option is set). This action has a **readline** command name *rlwrap-call-editor*

These special keys were chosen because are not currently bound to any readline action. If you don't like them, (or your window manager swallows them) they can be re-bound more sensibly by including lines like the following in your **~/.inputrc** :

```
"\M-\C-m": rlwrap-accept-line-and-forget # ESC-ENTER
"\C-xe":   rlwrap-call-editor            # CTRL-x e
```

cf. the *****[readline](https://linux.die.net/man/3/readline)** (3)*** manpage for more about re-binding keys

## Environment

**RLWRAP_HOME** :
: directory in which the history and completion files are kept.

**RLWRAP_EDITOR** (or else **EDITOR** , or else **VISUAL** ):
: editor to use for multi-line input. Example:

```
export RLWRAP_EDITOR="microemacs -l%L:%C"
export RLWRAP_EDITOR="vi +%L"
```

The last example is the default; %L and %C are replaced by line and column numbers corresponding to the cursor position in **rlwrap** 's edit buffer

**RLWRAP_FILTERDIR** :
: Any executable along your PATH can in theory be used as a filter, but because filters have to follow a rather outlandish protocol (cf. ***RlwrapFilter (3)*** ) it is a good idea to keep them separate. This is why **rlwrap** adds a special filter directory to $PATH just before launching a filter. By default, this is /usr/share/rlwrap/filters, but $RLWRAP_FILTERDIR is used if set.

## Signals

A number of signals are forwarded to *command* : HUP INT QUIT USR1 USR2 TERM and (by way of resizing *command* 's terminal) WINCH. Some care is taken to handle TSTP (usually a result of a CTRL-Z from the terminal) sensibly - for example, after suspending **rlwrap** in the middle of a line edit, continuing (by typing 'fg') will land you at the exact spot where you suspended it.

Filters that take more than 1 second to respond can be interrupted by a CTRL-C from the terminal (although **rlwrap** will not survive this)

If *command* changes the keystrokes that send a particular signal from the keyboard (like emacs, which uses CTRL-G instead of CTRL-C) **rlwrap** will do the same.

When *command* is killed by a signal, **rlwrap** will clean up, reset its signal handlers an then commit suicide by sending the same signal to itself. This means that your shell sees the same exit status as it would have seen without **rlwrap** .

## Redirection

When the standard input is not a terminal, editing input doesn't make sense, so **rlwrap** will ignore all options and simply execute *command* . When stdout (or stderr) is not a terminal, rlwrap will re-open it to /dev/tty (the users terminal) after it has started *command* , so that *command* 's output is redirected as expected, but keyboard input and **rlwrap** error messages are still visible.

The upshot of this is that **rlwrap** *command* behaves more or less like *command* when redirecting.

## Exit Status

non-zero after a **rlwrap** error, or else *command* 's exit status. **rlwrap** will always leave the terminal in a tidy state, even after a crash.

## Files

**rlwrap** expects its history and completion files in $RLWRAP_HOME, but uses .dotfiles in the user's home directory if this variable is not set. This will quickly become messy if you use **rlwrap** a lot.

$RLWRAP_HOME/ *command* _history, ~/. *command* _history
: History for *command*

$RLWRAP_HOME/ *command* _completions, ~/. *command* _completions
: Per-user completion word list for *command* . **rlwrap** never writes into this list, but one can combine **-l** and **-f** options to to simulate the effect of a **-r** option that works across invocations.

/usr/share/rlwrap/completions/ *command*
: System-wide completion word list for *command* . This file is only consulted if the per-user completion word list is not found.

$INPUTRC, ~/.inputrc
: 
  Individual **readline** initialisation file (See ***readline** (3)* for its format). **rlwrap** sets its *application name* to *command* (unless you use the **-C** option), enabling different behaviours for different commands. One could e.g. put the following lines in **~/.inputrc** :
  
  > ```
  > $if coqtop
  >     set show-all-if-ambiguous On
  > $endif
  > ```

making **rlwrap** show all completions whenever it runs **coqtop**

## BUGS and LIMITATIONS

Though it is flexible, delivers the goods (readline functionality), and adheres to the Unix "many small tools" paradigm, **rlwrap** is a kludge. It cannot know anything about *command* 's internal state, which makes context-sensitive completion impossible. Using the readline library from within *command* is still the best option.

Also, because "it takes two to tango" there is no way for **rlwrap** to synchronise its internal state with *command* , resulting in a number of subtle race conditions, where e.g. *command* may have changed the state of its terminal before **rlwrap** has read *command* output that was written before the state change. You will notice these races especially on a busy machine and with heavy "cooking" and filtering, when suddenly (and unpredictably) promtps or command output are garbled or incorrectly coloured.

Filtering is a very recent addition, and should be considered alpha quality.  
**rlwrap** can try, but often fails to, handle prompts that contain control characters. A flter may be used to clean up the prompt.

## Version

This manpage documents rlwrap version 0.37

## Authors

The readline library (written by Chet Ramey) does all the hard work behind the scenes, the pty-handling code has been taken practically unchanged from rxvt-2.7.10 (currently maintained by Geoff C. Wing), and completion word lists are managed by Damian Ivereigh's libredblack library. The few remaining lines of code were written by Hans Lub ([hanslub42@gmail.com](mailto:hanslub42@gmail.com)).

## See Also

*****[readline](https://linux.die.net/man/3/readline)** (3)*** **, ***RlwrapFilter** (3pm)***
: 
  Local variables:  
  mode:nroff  
  End: