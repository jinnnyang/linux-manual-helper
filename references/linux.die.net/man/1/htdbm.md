---
title: "htdbm(1): change DBM password databases - Linux man page"
source: "https://linux.die.net/man/1/htdbm"
---

# htdbm(1) - Linux man page

## Name

htdbm - Manipulate DBM password databases

## Synopsis

**htdbm** [ - **T** *DBTYPE* ] [ - **c** ] [ - **m** | - **d** | - **p** | - **s** ] [ - **t** ] [ - **v** ] [ - **x** ] *filename username*

**htdbm** - **b** [ - **T** *DBTYPE* ] [ - **c** ] [ - **m** | - **d** | - **p** | - **s** ] [ - **t** ] [ - **v** ] *filename username password*

**htdbm** - **n** [ - **c** ] [ - **m** | - **d** | - **p** | - **s** ] [ - **t** ] [ - **v** ] *username*

**htdbm** - **nb** [ - **c** ] [ - **m** | - **d** | - **p** | - **s** ] [ - **t** ] [ - **v** ] *username password*

**htdbm** - **v** [ - **T** *DBTYPE* ] [ - **c** ] [ - **m** | - **d** | - **p** | - **s** ] [ - **t** ] [ - **v** ] *filename username*

**htdbm** - **vb** [ - **T** *DBTYPE* ] [ - **c** ] [ - **m** | - **d** | - **p** | - **s** ] [ - **t** ] [ - **v** ] *filename username password*

**htdbm** - **x** [ - **T** *DBTYPE* ] [ - **m** | - **d** | - **p** | - **s** ] *filename username*

**htdbm** - **l** [ - **T** *DBTYPE* ]

## Summary

htdbm is used to manipulate the DBM format files used to store usernames and password for basic authentication of HTTP users via mod_authn_dbm. See the dbmmanage documentation for more information about these DBM files.

## Options

-b
: Use batch mode; *i.e.* , get the password from the command line rather than prompting for it. This option should be used with extreme care, since **the password is clearly visible** on the command line.

-c
: Create the *passwdfile* . If *passwdfile* already exists, it is rewritten and truncated. This option cannot be combined with the -n option.

-n
: Display the results on standard output rather than updating a database. This option changes the syntax of the command line, since the *passwdfile* argument (usually the first one) is omitted. It cannot be combined with the -c option.

-m
: Use MD5 encryption for passwords. On Windows, Netware and TPF, this is the default.

-d
: Use crypt() encryption for passwords. The default on all platforms but Windows, Netware and TPF. Though possibly supported by htdbm on all platforms, it is not supported by the *httpd* server on Windows, Netware and TPF.

-s
: Use SHA encryption for passwords. Facilitates migration from/to Netscape servers using the LDAP Directory Interchange Format (ldif).

-p
: Use plaintext passwords. Though htdbm will support creation on all platforms, the *httpd* daemon will only accept plain text passwords on Windows, Netware and TPF.

-l
: Print each of the usernames and comments from the database on stdout.

-t
: Interpret the final parameter as a comment. When this option is specified, an additional string can be appended to the command line; this string will be stored in the "Comment" field of the database, associated with the specified username.

-v
: Verify the username and password. The program will print a message indicating whether the supplied password is valid. If the password is invalid, the program exits with error code 3.

-x
: Delete user. If the username exists in the specified DBM file, it will be deleted.

*filename*
: The filename of the DBM format file. Usually without the extension .db, .pag, or .dir. If -c is given, the DBM file is created if it does not already exist, or updated if it does exist.

*username*
: The username to create or update in *passwdfile* . If *username* does not exist in this file, an entry is added. If it does exist, the password is changed.

*password*
: The plaintext password to be encrypted and stored in the DBM file. Used only with the -b flag.

-T *DBTYPE*
: Type of DBM file (SDBM, GDBM, DB, or "default").

## Bugs

One should be aware that there are a number of different DBM file formats in existence, and with all likelihood, libraries for more than one format may exist on your system. The three primary examples are SDBM, NDBM, GNU GDBM, and Berkeley/Sleepycat DB 2/3/4. Unfortunately, all these libraries use different file formats, and you must make sure that the file format used by *filename* is the same format that htdbm expects to see. htdbm currently has no way of determining what type of DBM file it is looking at. If used against the wrong format, will simply return nothing, or may create a different DBM file with a different name, or at worst, it may corrupt the DBM file if you were attempting to write to it.

One can usually use the file program supplied with most Unix systems to see what format a DBM file is in.

## Exit Status

htdbm returns a zero status ("true") if the username and password have been successfully added or updated in the DBM File. htdbm returns 1 if it encounters some problem accessing files, 2 if there was a syntax problem with the command line, 3 if the password was entered interactively and the verification entry didn't match, 4 if its operation was interrupted, 5 if a value is too long (username, filename, password, or final computed record), 6 if the username contains illegal characters (see the Restrictions section), and 7 if the file is not a valid DBM password file.

## Examples

```
htdbm /usr/local/etc/apache/.htdbm-users jsmith
```

Adds or modifies the password for user jsmith. The user is prompted for the password. If executed on a Windows system, the password will be encrypted using the modified Apache MD5 algorithm; otherwise, the system's crypt() routine will be used. If the file does not exist, htdbm will do nothing except return an error.

```
htdbm -c /home/doe/public_html/.htdbm jane
```

Creates a new file and stores a record in it for user jane. The user is prompted for the password. If the file exists and cannot be read, or cannot be written, it is not altered and htdbm will display a message and return an error status.

```
htdbm -mb /usr/web/.htdbm-all jones Pwd4Steve
```

Encrypts the password from the command line (Pwd4Steve) using the MD5 algorithm, and stores it in the specified file.

## Security Considerations

Web password files such as those managed by htdbm should *not* be within the Web server's URI space -- that is, they should not be fetchable with a browser.

The use of the -b option is discouraged, since when it is used the unencrypted password appears on the command line.

## Restrictions

On the Windows and MPE platforms, passwords encrypted with htdbm are limited to no more than 255 characters in length. Longer passwords will be truncated to 255 characters.

The MD5 algorithm used by htdbm is specific to the Apache software; passwords encrypted using it will not be usable with other Web servers.

Usernames are limited to 255 bytes and may not include the character :.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskULt5tjY9yBUi-lr0G19fw4uSRkmbxLyKnd42ym2odLaiHoqmZGEO6zmtNZ_l-yW55ac6A6WaMH5FTaHy05obkR2bOe1St7_5AgWoqFTSI-Ht9JXRIWgfFqQ9XGOjceLHAPuQ2uDiJJw-icESizSg3SV3ebiSS532wQt2QOXaLl_skLZtsDSrTCDJKIidT97QyTtRyPdr8A_fgBIGOZCtb26DUbmEBLzsj0j4srUs3HyE1m3poXd17aAmDB-8oXUO3cgc_saD_GUWp5uPo1pkdCSynjyBKnA8ApEh72m2I8M96xXOd693gNVB1Vbm5Cf5IieQJVwqquIPUvUKNeuPPJkjH2u67fcyJ0FzFbAgXxyWVDTY1GvPUknrJ63nJW_h9y1D2Vp_SKnTOeNRB-U2AHPfYDFtU5wwp1rLRNAgDTPBr2Fzt0kaNpEqaJNraTD1C1j7pGBShlO_YCsrt6aas1rgUn1voAReHTJmkePFQO_zrjyFSVGtVBgPLBNisH028HNILlqrPNszgrE1clvcoa0cQvDqyxRy2gOsa1eIBVdqx4rGEUkiTBfa2JvTQKnUgQt7FSubtGYa_8bIco3K8BVlH2xwyYvdx7uOOKbJCrHFmUSACtTzf7Ru_Oro4bM-cTyLvHmk_p_pe7def6odXJmd6Zrev74avFhdFcbKCTiUCdbKjdJ_jcXR0jdELLAiztNMlzMBk464Gw3c_wttgiKgSZ3EAyMIXiwr3_GWkH53VxL0xrIQJaj-I1dPtXQ0ZMHJyrcJnqrBnoS4nx7Zie3iYCevTLrDD5PY6fbS3TSdyQOUEAPgxFbcLKm6UJ-O0Gg8kCTlaGomzQDv1UVIwRHUJVf88jGKtrD35R91B5leOgYzdDx9aSD3u-6wbM0RB9nnvhmImm2bXOVfEj71QnUeK0nCoT0A_m7mFx_885_DFb8HcFvQy8aikvopzriUkuHoBKFEFSuF4d7Js0s1Yd9FKdZT7gDggMfuUmQ1VjH1dHbFgTXFl_UF2GJlqJ9bJqWnDkjFW8KYDsZkOQOFnijQBZg7atgW7t83tA8uYddu1sN_kJ4f3OlclZqbkbhUIpILUcCtAsJVEV87p3G0pX1uk5OktazqKY0ml5g_JkG-wDUIM8081n2vb8ATeftXT8UgXtqIrcFzXMcj22oRlEoKCs4Kp8Ptejf_iGlQh8vdMsCzozLpN_ZjT5wHzHl-uiKhy6dvhJ5VHLDPlVBfOuoapWN8N_6eQoT4vLCr6-X0XJRKPRDx_Lrg61VPScOgiShCYEKh_6xOlQaLBnlY7DtgSbVQiDwMv2b_Xbkw-gxnL7rYw__dKvMJ0x17nLXV5lwAHEhKc13QE0hrG4z_8-30y2NmFrN5ew6l0-SJ-B17-hZVQNgzGTfAvwGd_kHG9oWr6hawpcYOEzpxQR6R-9m50FsOKF199OO2ZLUsRRSyOW0du5D9oqOnzo1Plo1uJlrHrbUE9Dg5ClMdm-rTPkZL0su5RcMN_aARISrvxzKotFN62HpCoLitkY0L8LrmMYb0NVyNRJNYw-R1ABiCcIjgx6yMgyeFsevYzDpHy5MfV1bKFtG7r3Jzph1TzEZO0TQFJqzbyf_P0UG6Dh9IbfNwsTZDygyMen_o7a3X1RHK7cQ1-D4Iiy_SzD_unAMVtAHk-ZVWLpGtKuJjCbNJmXjrfBu_rBJBstcGfiOQ-zRFFqtB2HxIbc16k12nZS8yGRP77Tgdv6jbh8d0kBNpYK9WA0h5e0Nysp63ZhtFQte9Fd3aUVq82p-JlC4vAtc6qlyieIgg5-2_2fWcHXMTKu6TFeps367GYQbq8nvwwu7Dy7ewxwNm4SPSKzvZjKxbq5Em3YuqkfWVcTGb14UNU9hoi-wVl3eKAc8t4KXuskn0-v_ormTgV8lA-sj3iph0zqSQhC9_tzr9xA4c7a3DkVv5D6ucfOReBIVC6PROfyczf0EzvSHy_SCIc-nOLM6MG9JXuAPqI6Uz1B9gLVrgW4Frf-6T9ZWdoBLFmHO04WnU2nPHmtvtGaj5cuO4Uz8OYl5PBHR_yz1e42PW96_tXkIIAiUj7Cx516C5_0huNHMe4lpVL0WgF2I6rDVKIQ-_3nw3RAMwlxMIECW1_xDpFue036PK8h9cfLPKYFz5t-nCmt1bOWjNnbcg2t8FQN1PVIHImgtyFRtOa-xDd00XROExB3NkCdCYyA4_CAX9iqpejR6L5beBx7U58iuWlh8BMt74fo5g-DvafejjaZMueARAaZhsK9q777BqSfGDJWBKknnRvJc8n-mkJvIWreL6sRKaOXlyEx-A0x6_6ZmNmLzg0vTseA5vOF8f-U9X-Y2y2iAgy_ETIFU3i_JSjyDvhj2iGb0364s1fFN15O4sTJ_8QCliobb6PmgWfg0Y-XRD6VhaZSy4Zf1jtweQx_VJ6gehgpeKwfOnROO5I0yMJXqB8t9XtVFsmNGxUaNETkkB5S2voCVs1PTbeQOZhO_VUgCaF8Hxs&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTkldl6NHceHHy34xlNnWKNak9gpSC5kSPjr3XdTzhJxAkus6aEMBbg7eL_KaBh0qknp-2JqgDtEY_Q-wzRmWggG2Fj2g)