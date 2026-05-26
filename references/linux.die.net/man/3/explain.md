---
title: explain(3) - Linux man page
source: "https://linux.die.net/man/3/explain"
---

# explain(3) - Linux man page

## Name

libexplain - Explain errno values returned by libc functions

## Synopsis

cc ... -lexplain;

#include <libexplain/libexplain.h>

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/14013705109626139150)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVDN_fmACao2ELKv_7OsPlKutkQrXgfmDhwGAsNr_hxYKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE2QFP0Nna7JZUACF23vJoORheP-yAf6Nx5kTkySqqj1BxwF5K52_eFlZZTkflaJiziDWFWjNqwC9cmbUxoUe4OWM8Tq7d56NqFkQBm7KaFRiRLwyhok56x-GYH8e4yk73Ac_KcTwRMWO-dbv46HaoBj28CvbUu1j8xALid52obrsLRVgBDhwX3a4EgICWMRTh-1EIIDLDpm2D35XLYEClmAr4N0rsV-DO5Ck_R1l3TbPTWt2dfpUo3ZfBy0yvUc3WR_qFIm8vwdNk9Ftsmw6SJFqkG69I5q5PmOktwATo0MvY3AWIBam9y9tYoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYyvuUp6yylAOxCQU7jhZz_ys_gAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMI4sKWp6yylAMVqz97Bx2UVSui8A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAHAM-UASCjE4NjI3Nzk2NDIYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIjbuWp6yylAMVqz97Bx2UVSuiEAEYASAAEgLfBfD_BwE&num=1&cid=CAQS0gEABaugfc0AEnFuFmbfCYx5Vw9_m55S3gLqDFNwJrxtw47l8OEFHGrcHDOas6Gb5cvAxeWadOD7NusPAGHDVFrxZNbQV0hrQ6PGkOuCmvH2UahuvLK5TIwpgDsd9NY2jRuzSrptHi_is4Y7_OXU3YC9poPUZRzJzkmF5fGtuv9-PV_ItOi_SSjsKnDtu1S2eQLjX8bdBPITuS2gPFwb70UcvI9eLwtXskskLPPbIpDP13UMnQzYaXr2XC-zzd8HliZ21Wz4lX9aFkuZ5gGqWWis_UgYAQ&sig=AOD64_3Igl4TS_8QyqwFxVfM2y1vdmueHw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/advanced-military-vert/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D196680542312%26utm_campaign%3D23814397609%26utm_content%3D807491413091%26utm_term%3D%26camp_name%3D%26asn%3D%26gad_source%3D5%26gad_campaignid%3D23814397609%26gclid%3DEAIaIQobChMIjbuWp6yylAMVqz97Bx2UVSuiEAEYASAAEgLfBfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWgGKboVEQKzVHDoyKnKTK446XghMztWep1497VABlLAylfkjfFC2SV2Da5dB_FxF5na7E_VFJ0dEuD1lssWg-ZQQ9LOH3QgXv7LIs4iBOSqMl2FanaVUQh2eVArX_yofg4ovxtHw0tN11QzOY72yxnRDwToR8U7YaPafclb-wff-sNomOCjYtFJ0IVMh-RifgKb5N1S9IRZ_jfXo_GT-F5ZijEOUqqf_h8-ZGsu3Y81dDRE_ZNSjIIdnZsrmes7IGezMYFjpWjkISVq_XQdriyj7eclhn4bnIAv1W3seuDYlFgeJFQdB551it-YwzRh2X7bbDsnZPg9oYlC_M2neXDgFGTLytJW9VdpMBJa89Am1NKR0fuUuJ6M9lTptB4_k26dXvlFFRA1hBt6ZZrRS0KPJj6LXGv9cf1jPdyo_nDqQxqw_mL8buYJrsHhlOqihYWrHjH0L--zAxtIwb0Z8COqK-KcfKb61aRbZKbcjIi5pNFBRyz4A-cYRHbZzXjSymHmfVsUCGNX3xaIMSJtOQGSORHhkyiapKealk1sVBPpZ8EaOAVDr3H6utNjzdAKOMwW7TFJYHbSqKecXlnsDRWQTitf4PtpDSs7z5v9dbrHPyUzpvv6JWs6fyGICf0p7HzSXsYIOjQF0tpkOX9TGw8HsgV2rMghyqThL3HhXCL2BzVXte1o3yDOkERqweOI-qYEqJTMlHHDOAaJCr3HsY240qWDfnuYVVar2qVR2iMSo-QTZpmHAlpSs2m_ljQseYYgyr1sdxsf02xnE1yae6DsjGtXxGHr8K8jW7NuxcbRHCXeNxfy2SFdBaHmuBUjsuSXEsxx4STc1FyfPdHWzdfZy6Okdxym_S8M7X4xDvSYSOqs6u11FcXI6x-kIfbpgVu6z56TXb2d2v8hhcjPG78zwB71Tq7QOJqsV5DpJLtIoNDItY_toW0JWpKbjcdy8Bjpy64pdAJslFqcN13z2G_nKrY3_2PtlCvGFy24ZiRxmE9yJNtFLOC8yMnQuCZw2zakIdzSSLmbG2ak-DGzvrv-BIoe9fCAHSYtxjvTAtHD5D7zI6kGbCZ0VPevqnDN2NUrL3y80zb_4LPdjcC19Dch70SdO5NtYcp9eJ57WG65vhH2-ZM735KpQbrEfVk9cae8R3aOfTd3LT_XNeTPTZqVx1CQOusEs5W3AKBJlAIgt37f8g1CAf81bxnHq6BCtWxpuhN0OqlBJrYfLS59k3-m9vxGjoV6B28pQEQw7Ph2QqyqwuplQrifll9X5SuQ_UEJoZbVMFhI5RgcoT-BNcuTPYoq63Omh87Jza9xlvJQnxHt1oHiFMdb6CSrrAj1uXOB03rqdzlswojTOu3xxCVdS4ER7EWWmPTcbL4oEyD6njyeR10sCo6j2z5jYhjn2uTaRL80S7siTEKOG4H_gEKRh1N1rKuvXDiH3p8-A-wwtMvc1sElZ-ZnUdsm1U0uZmfnQCQmYt-syj--igiywTe7sCADCouToKiDbvECzrc-ZpPBbaaUx0WQlegQFejkMjDMFZ75IrSrCSezZB3GsUosOsEFBhvbCDZL4HdeqVweNh_DU8aVkOJtN_IzVHdx6r55MESVqRNB9fXHUHpzKvk0Bi_LQWXUvfyy8knMoeMS4n0vlgonyW7zG97psVztgBKmdXLdANa_42VlpICBD1zQOmuxzcBq5HyP48nAqsV7-dYONFdoBMjnL4Qlk1oBtu-XTqoPqq7O8Ybn76Gm3hLTx99miTTYVdBuaB7qBg3VmqXD8hWmzANfWCMY8-XQ6DSImRJ_uPvWQ0QWS0NlZTMUrtFZBTjBri0nPuJGZIsYe7q68TmS6LfbYkHoxAcBNi1i3gyB0oFSce1-DUkIftut8HuKiS0Gi6JepvgpHYXVSk5R7AwjUYKxz4pt7J8hkYjXglyb-Up6cB8X7m9CVQhL00jb02YCc8l8G9AkEfxJHWxENxVBNpxAbJL6Pl_xq3aNor9OFcQB9_uGsQWmWqDqSyWVcxSDMA4bwPDmM8NycMiedwtRIYRqnxZj_PdMbBFRj1aWYoVGTNKYUVaBiKvrNW0iSmEjrYImwTlO3yfBbfIUN63LqsdiyotojqD3k0XAHasTxPhiQkoJax7Kj_hSaDve716eG97QFq7Q0Bn0KwPo5c2L3BQMfwPa3YgCHK8Kh6SWTHfKa6DaaE6847VDnc7msguK8-3UWEjxXKS9dHuQysi7AM8vJYemzL5C5NxFI0WECrlDmya7GScPxaMmH6rzeBdZTwyvzDw-LxZCaimsqr8ALStrsAMhGOWqAKN3DTIdim41WEFdaFfBKoGA8pzmGGsWcUhP6DYmHiNsn2QWYfB3k_yrpsihYR6wFLHhX8&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSlRmHUUMIC74-B28ZKgX7-e-1ytxdqQPXivFHX67xjBXrZYuhXSrG6OO9TpsT3yDZVOivu7ksW-VC94Z11uFzdsQ6uow)

The libexplain library exists to give explanations of error reported by system calls. The error message returned by **[strerror](https://linux.die.net/man/3/strerror)** (3) tend to be quite cryptic. By providing a specific error report for each system call, a more detailed error message is possible, usually identifying and describing the specific cause from amongst the numerous meanings each *errno* value maps to.

**Race Condition**

The explanation of the cause of an error is dependent on the environment of the error to remain unchanged, so that when libexplain gets around to looking for the cause, the cause is still there. On a running system, and particularly a multi-user system, this is not always possible.

If an incorrect explanation is provided, it is possible that the cause is no longer present.

**Compiling**

Assuming the library header files has been installed into /usr/include, and the library files have been installed into /usr/lib, compiling against libexplain requires no special -I options.

When linking your pograms, add -lexplain to the list of libraries at the end of your link line.
: cc ... -lexplain

When you configure your package with GNU Autoconf, you need the large file support macro
: AC_SYS_LARGEFILE

If you aren't using GNU Autoconf, you will have to work out the needed large file support requirements yourdelf.

There is a **[pkg-config](https://linux.die.net/man/1/pkg-config)** (1) package for you to use, too:
: CFLAGS="$CFLAGS 'pkg-config libexplain --cflags'" LIBS="$LIBS 'pkg-config libexplain --libs'"

This can make figuring out the command line requirements much easier.

**Environment Variable**

The EXPLAIN_OPTIONS environment variable may be used to control some of the content in the messages. Options are separated by comma (",") characters.

There are three ways to set an option:
1.

The form " *name* = *value* " may be used explicitly. The values "true" and "false" are used for boolean options.

2.

An option name alone is interpreted to mean " *name* =true".

3.

The form "no- *name* " is interpreted to mean " *name* =false".
The following options are available:
debug

Additional debugging messages for libexplain developers. Not generally useful to clients of the library.
: Default: false.

extra-device-info
: Additional information for block and character special devices is printed when naming a file and its type.  
  Default: true

numeric-errno
: This option includes the numeric *errno* value in the message, *e.g.* "(2, ENOENT)" rather than "(ENOENT)". Disabling this option is generally of use in automated testing, to prevent UNIX dialect differences from producing false negatives.  
  Default: true

dialect-specific
: This controls the presence of explanatory text specific to a particular UNIX dialect. It also suppresses printing system specific maximums. Disabling this option is generally of use in automated testing, to prevent UNIX dialect differences from producing false negatives.  
  Default: true.

hanging-indent
: This controls the hanging indent depth used for error message wrapping. By default no hanging indent is used, but this can sometimes obfuscate the end of one error message and the beginning of another. A hanging indent results in continuation lines starting with white spoace, similar to RFC822 headers. A value of 0 means no hanging indent (all lines flush with left margin). A common value to use is 4: it doesn't consume to much of each line, and it is a clear indent. The program may choose to override the environment variable using the **explain_option_hanging_indent_set** (3) function. The hanging indent is limited to 10% of the terminal width.  
  Default: 0

internal-strerror
: This option controls the source of system eror message texts. If false, it uses ***strerorP** (3) for the text. If true, it uses internal string for the text. This is mostly of use for automated testing, to avoid false negatives induced by inconsistencies across Unix implementations.  
  Default: false.*

*program-name*
: This option controls the inclusion of the program name at the start of error messages, by the explain_*_or_die and explain_*_on_error functions. This helps users understand which command is throwing the error. Disabling this option may be of some interest to script writers. Program developers can use the **explain_program_name_set** (3) function to set the name of the command, if they wish to override the name that libexplain would otherwise obtain from the operating system. Program developers can use the **explain_program_name_assemble** (3) function to trump this option.  
  Default: true.

symbolic-mode-bits
: This option controls how permission mode bits are represented in error messages. Setting this option to true will cause symbolic names to be printed ( *e.g.* S_IRUSR | S_IWUSR | S_IRGRP | S_IROTH). Setting this option to false will cause octal values to be printed ( *e.g.* 0644).  
  Default: false.

## Supported System Calls

Each supported system call has its own *man* page.

**[explain_accept](https://linux.die.net/man/3/explain_accept)** (3)
: Explain **[accept](https://linux.die.net/man/2/accept)** (2) errors

**[explain_accept_or_die](https://linux.die.net/man/3/explain_accept_or_die)** (3)
: accept a connection on a socket and report errors

**[explain_accept4](https://linux.die.net/man/3/explain_accept4)** (3)
: Explain **[accept4](https://linux.die.net/man/2/accept4)** (2) errors

**[explain_accept4_or_die](https://linux.die.net/man/3/explain_accept4_or_die)** (3)
: accept a connection on a socket and report errors

**[explain_access](https://linux.die.net/man/3/explain_access)** (3)
: Explain **[access](https://linux.die.net/man/2/access)** (2) errors

**[explain_access_or_die](https://linux.die.net/man/3/explain_access_or_die)** (3)
: check permissions for a file and report errors

**[explain_acct](https://linux.die.net/man/3/explain_acct)** (3)
: Explain **[acct](https://linux.die.net/man/2/acct)** (2) errors

**[explain_acct_or_die](https://linux.die.net/man/3/explain_acct_or_die)** (3)
: process accounting control and report errors

**[explain_adjtime](https://linux.die.net/man/3/explain_adjtime)** (3)
: Explain **adjtime** (2) errors

**[explain_adjtime_or_die](https://linux.die.net/man/3/explain_adjtime_or_die)** (3)
: smoothly tune kernel clock and report errors

**[explain_adjtimex](https://linux.die.net/man/3/explain_adjtimex)** (3)
: Explain **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2) errors

**[explain_adjtimex_or_die](https://linux.die.net/man/3/explain_adjtimex_or_die)** (3)
: tune kernel clock and report errors

**[explain_bind](https://linux.die.net/man/3/explain_bind)** (3)
: Explain **[bind](https://linux.die.net/man/2/bind)** (2) errors

**[explain_bind_or_die](https://linux.die.net/man/3/explain_bind_or_die)** (3)
: bind a name to a socket and report errors

**[explain_calloc](https://linux.die.net/man/3/explain_calloc)** (3)
: Explain **[calloc](https://linux.die.net/man/3/calloc)** (3) errors

**[explain_calloc_or_die](https://linux.die.net/man/3/explain_calloc_or_die)** (3)
: Allocate and clear memory and report errors

**[explain_chdir](https://linux.die.net/man/3/explain_chdir)** (3)
: Explain **[chdir](https://linux.die.net/man/2/chdir)** (2) errors

**[explain_chdir_or_die](https://linux.die.net/man/3/explain_chdir_or_die)** (3)
: change working directory and report errors

**[explain_chmod](https://linux.die.net/man/3/explain_chmod)** (3)
: Explain **[chmod](https://linux.die.net/man/2/chmod)** (2) errors

**[explain_chmod_or_die](https://linux.die.net/man/3/explain_chmod_or_die)** (3)
: change permissions of a file and report errors

**[explain_chown](https://linux.die.net/man/3/explain_chown)** (3)
: Explain *chown* errors

**[explain_chown_or_die](https://linux.die.net/man/3/explain_chown_or_die)** (3)
: change ownership of a file and report errors

**[explain_chroot](https://linux.die.net/man/3/explain_chroot)** (3)
: Explain **[chroot](https://linux.die.net/man/2/chroot)** (2) errors

**[explain_chroot_or_die](https://linux.die.net/man/3/explain_chroot_or_die)** (3)
: change root directory and report errors

**[explain_close](https://linux.die.net/man/3/explain_close)** (3)
: Explain **[close](https://linux.die.net/man/2/close)** (2) errors

**[explain_close_or_die](https://linux.die.net/man/3/explain_close_or_die)** (3)
: close a file descriptor and report errors

**[explain_closedir](https://linux.die.net/man/3/explain_closedir)** (3)
: Explain **[closedir](https://linux.die.net/man/3/closedir)** (3) errors

**[explain_closedir_or_die](https://linux.die.net/man/3/explain_closedir_or_die)** (3)
: close a directory and report errors

**[explain_connect](https://linux.die.net/man/3/explain_connect)** (3)
: Explain **[connect](https://linux.die.net/man/2/connect)** (2) errors

**[explain_connect_or_die](https://linux.die.net/man/3/explain_connect_or_die)** (3)
: initiate a connection on a socket and report errors

**[explain_creat](https://linux.die.net/man/3/explain_creat)** (3)
: Explain **[creat](https://linux.die.net/man/2/creat)** (2) errors

**[explain_creat_or_die](https://linux.die.net/man/3/explain_creat_or_die)** (3)
: create and open a file and report errors

**[explain_dirfd](https://linux.die.net/man/3/explain_dirfd)** (3)
: Explain **[dirfd](https://linux.die.net/man/3/dirfd)** (3) errors

**[explain_dirfd_or_die](https://linux.die.net/man/3/explain_dirfd_or_die)** (3)
: get directory stream file descriptor and report errors

**[explain_dup](https://linux.die.net/man/3/explain_dup)** (3)
: Explain **[dup](https://linux.die.net/man/2/dup)** (2) errors

**[explain_dup_or_die](https://linux.die.net/man/3/explain_dup_or_die)** (3)
: duplicate a file descriptor and report errors

**[explain_dup2](https://linux.die.net/man/3/explain_dup2)** (3)
: Explain **[dup2](https://linux.die.net/man/2/dup2)** (2) errors

**[explain_dup2_or_die](https://linux.die.net/man/3/explain_dup2_or_die)** (3)
: duplicate a file descriptor and report errors

**[explain_eventfd](https://linux.die.net/man/3/explain_eventfd)** (3)
: Explain **[eventfd](https://linux.die.net/man/2/eventfd)** (2) errors

**[explain_eventfd_or_die](https://linux.die.net/man/3/explain_eventfd_or_die)** (3)
: create a file descriptor for event notification and report errors

**[explain_execlp](https://linux.die.net/man/3/explain_execlp)** (3)
: Explain **[execlp](https://linux.die.net/man/3/execlp)** (3) errors

**[explain_execlp_or_die](https://linux.die.net/man/3/explain_execlp_or_die)** (3)
: execute a file and report errors

**[explain_execve](https://linux.die.net/man/3/explain_execve)** (3)
: Explain **[execve](https://linux.die.net/man/2/execve)** (2) errors

**[explain_execve_or_die](https://linux.die.net/man/3/explain_execve_or_die)** (3)
: execute program and report errors

**[explain_execvp](https://linux.die.net/man/3/explain_execvp)** (3)
: Explain **[execvp](https://linux.die.net/man/3/execvp)** (3) errors

**[explain_execvp_or_die](https://linux.die.net/man/3/explain_execvp_or_die)** (3)
: execute program and report errors

**[explain_exit](https://linux.die.net/man/3/explain_exit)** (3)
: print an explanation of exit status before exiting

**[explain_fchdir](https://linux.die.net/man/3/explain_fchdir)** (3)
: Explain **[fchdir](https://linux.die.net/man/2/fchdir)** (2) errors

**[explain_fchmod](https://linux.die.net/man/3/explain_fchmod)** (3)
: Explain **[fchmod](https://linux.die.net/man/2/fchmod)** (2) errors

**[explain_fchmod_or_die](https://linux.die.net/man/3/explain_fchmod_or_die)** (3)
: change permissions of a file and report errors

**[explain_fchown](https://linux.die.net/man/3/explain_fchown)** (3)
: Explain **[fchown](https://linux.die.net/man/2/fchown)** (2) errors

**[explain_fchown_or_die](https://linux.die.net/man/3/explain_fchown_or_die)** (3)
: change ownership of a file and report errors

**[explain_fclose](https://linux.die.net/man/3/explain_fclose)** (3)
: Explain **fclose** (2) errors

**[explain_fclose_or_die](https://linux.die.net/man/3/explain_fclose_or_die)** (3)
: close a stream and report errors

**[explain_fcntl](https://linux.die.net/man/3/explain_fcntl)** (3)
: Explain **[fcntl](https://linux.die.net/man/2/fcntl)** (2) errors

**[explain_fcntl_or_die](https://linux.die.net/man/3/explain_fcntl_or_die)** (3)
: Manipulate a file descriptor and report errors

**[explain_fdopen](https://linux.die.net/man/3/explain_fdopen)** (3)
: Explain **[fdopen](https://linux.die.net/man/3/fdopen)** (3) errors

**[explain_fdopen_or_die](https://linux.die.net/man/3/explain_fdopen_or_die)** (3)
: stream open function and report errors

**[explain_fdopendir](https://linux.die.net/man/3/explain_fdopendir)** (3)
: Explain **[fdopendir](https://linux.die.net/man/3/fdopendir)** (3) errors

**[explain_fdopendir_or_die](https://linux.die.net/man/3/explain_fdopendir_or_die)** (3)
: open a directory and report errors

**[explain_feof](https://linux.die.net/man/3/explain_feof)** (3)
: Explain **[feof](https://linux.die.net/man/3/feof)** (3) errors

**[explain_feof_or_die](https://linux.die.net/man/3/explain_feof_or_die)** (3)
: check and reset stream status and report errors

**[explain_ferror](https://linux.die.net/man/3/explain_ferror)** (3)
: Explain **[ferror](https://linux.die.net/man/3/ferror)** (3) errors

**[explain_ferror_or_die](https://linux.die.net/man/3/explain_ferror_or_die)** (3)
: check stream status and report errors

**[explain_fflush](https://linux.die.net/man/3/explain_fflush)** (3)
: Explain **[fflush](https://linux.die.net/man/3/fflush)** (3) errors

**[explain_fflush_or_die](https://linux.die.net/man/3/explain_fflush_or_die)** (3)
: flush a stream and report errors

**[explain_fgetc](https://linux.die.net/man/3/explain_fgetc)** (3)
: Explain **[fgetc](https://linux.die.net/man/3/fgetc)** (3) errors

**[explain_fgetc_or_die](https://linux.die.net/man/3/explain_fgetc_or_die)** (3)
: input of characters and report errors

**[explain_fgetpos](https://linux.die.net/man/3/explain_fgetpos)** (3)
: Explain **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) errors

**[explain_fgetpos_or_die](https://linux.die.net/man/3/explain_fgetpos_or_die)** (3)
: reposition a stream and report errors

**[explain_fgets](https://linux.die.net/man/3/explain_fgets)** (3)
: Explain **[fgets](https://linux.die.net/man/3/fgets)** (3) errors

**[explain_fgets_or_die](https://linux.die.net/man/3/explain_fgets_or_die)** (3)
: input of strings and report errors

**[explain_fileno](https://linux.die.net/man/3/explain_fileno)** (3)
: Explain **[fileno](https://linux.die.net/man/3/fileno)** (3) errors

**[explain_fileno_or_die](https://linux.die.net/man/3/explain_fileno_or_die)** (3)
: check and reset stream status and report errors

**[explain_flock](https://linux.die.net/man/3/explain_flock)** (3)
: Explain **[flock](https://linux.die.net/man/2/flock)** (2) errors

**[explain_flock_or_die](https://linux.die.net/man/3/explain_flock_or_die)** (3)
: apply or remove an advisory lock on an open file and report errors

**[explain_fopen](https://linux.die.net/man/3/explain_fopen)** (3)
: Explain **[fopen](https://linux.die.net/man/3/fopen)** (3) errors

**explain_fopen_or_die** (2)
: open files and report errors

**[explain_fork](https://linux.die.net/man/3/explain_fork)** (3)
: Explain **[fork](https://linux.die.net/man/2/fork)** (2) errors

**[explain_fork_or_die](https://linux.die.net/man/3/explain_fork_or_die)** (3)
: create a child process and report errors

**[explain_fpathconf](https://linux.die.net/man/3/explain_fpathconf)** (3)
: Explain **[fpathconf](https://linux.die.net/man/3/fpathconf)** (3) errors

**[explain_fpathconf_or_die](https://linux.die.net/man/3/explain_fpathconf_or_die)** (3)
: get configuration values for files and report errors

**[explain_fprintf](https://linux.die.net/man/3/explain_fprintf)** (3)
: Explain **[fprintf](https://linux.die.net/man/3/fprintf)** (3) errors

**[explain_fprintf_or_die](https://linux.die.net/man/3/explain_fprintf_or_die)** (3)
: formatted output conversion and report errors

**[explain_fpurge](https://linux.die.net/man/3/explain_fpurge)** (3)
: Explain **[fpurge](https://linux.die.net/man/3/fpurge)** (3) errors

**[explain_fpurge_or_die](https://linux.die.net/man/3/explain_fpurge_or_die)** (3)
: purge a stream and report errors

**[explain_fputc](https://linux.die.net/man/3/explain_fputc)** (3)
: Explain **[fputc](https://linux.die.net/man/3/fputc)** (3) errors

**[explain_fputc_or_die](https://linux.die.net/man/3/explain_fputc_or_die)** (3)
: output of characters and report errors

**[explain_fputs](https://linux.die.net/man/3/explain_fputs)** (3)
: Explain **[fputs](https://linux.die.net/man/3/fputs)** (3) errors

**[explain_fputs_or_die](https://linux.die.net/man/3/explain_fputs_or_die)** (3)
: write a string to a stream and report errors

**[explain_fread](https://linux.die.net/man/3/explain_fread)** (3)
: Explain **[fread](https://linux.die.net/man/3/fread)** (3) errors

**[explain_fread_or_die](https://linux.die.net/man/3/explain_fread_or_die)** (3)
: binary stream input and report errors

**[explain_freopen](https://linux.die.net/man/3/explain_freopen)** (3)
: Explain **[freopen](https://linux.die.net/man/3/freopen)** (3) errors

**[explain_freopen_or_die](https://linux.die.net/man/3/explain_freopen_or_die)** (3)
: open files and report errors

**[explain_fseek](https://linux.die.net/man/3/explain_fseek)** (3)
: Explain **[fseek](https://linux.die.net/man/3/fseek)** (3) errors

**[explain_fseek_or_die](https://linux.die.net/man/3/explain_fseek_or_die)** (3)
: reposition a stream and report errors

**[explain_fsetpos](https://linux.die.net/man/3/explain_fsetpos)** (3)
: Explain **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) errors

**[explain_fsetpos_or_die](https://linux.die.net/man/3/explain_fsetpos_or_die)** (3)
: reposition a stream and report errors

**[explain_fstat](https://linux.die.net/man/3/explain_fstat)** (3)
: Explain **[fstat](https://linux.die.net/man/3/fstat)** (3) errors

**[explain_fstat_or_die](https://linux.die.net/man/3/explain_fstat_or_die)** (3)
: get file status and report errors

**[explain_fstatfs](https://linux.die.net/man/3/explain_fstatfs)** (3)
: Explain **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) errors

**[explain_fstatfs_or_die](https://linux.die.net/man/3/explain_fstatfs_or_die)** (3)
: get file system statistics and report errors

**[explain_fstatvfs](https://linux.die.net/man/3/explain_fstatvfs)** (3)
: Explain **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) errors

**[explain_fstatvfs_or_die](https://linux.die.net/man/3/explain_fstatvfs_or_die)** (3)
: get file system statistics and report errors

**[explain_fsync](https://linux.die.net/man/3/explain_fsync)** (3)
: Explain **[fsync](https://linux.die.net/man/2/fsync)** (2) errors

**[explain_fsync_or_die](https://linux.die.net/man/3/explain_fsync_or_die)** (3)
: synchronize a file's in-core state with storage device and report errors

**[explain_ftell](https://linux.die.net/man/3/explain_ftell)** (3)
: Explain **[ftell](https://linux.die.net/man/3/ftell)** (3) errors

**[explain_ftell_or_die](https://linux.die.net/man/3/explain_ftell_or_die)** (3)
: get stream position and report errors

**[explain_ftime](https://linux.die.net/man/3/explain_ftime)** (3)
: Explain **[ftime](https://linux.die.net/man/3/ftime)** (3) errors

**[explain_ftime_or_die](https://linux.die.net/man/3/explain_ftime_or_die)** (3)
: return date and time and report errors

**[explain_ftruncate](https://linux.die.net/man/3/explain_ftruncate)** (3)
: Explain **[ftruncate](https://linux.die.net/man/2/ftruncate)** (2) errors

**[explain_ftruncate_or_die](https://linux.die.net/man/3/explain_ftruncate_or_die)** (3)
: truncate a file to a specified length and report errors

**[explain_futimes](https://linux.die.net/man/3/explain_futimes)** (3)
: Explain **[futimes](https://linux.die.net/man/3/futimes)** (3) errors

**[explain_futimes_or_die](https://linux.die.net/man/3/explain_futimes_or_die)** (3)
: Execute **[futimes](https://linux.die.net/man/3/futimes)** (3) and report errors

**[explain_fwrite](https://linux.die.net/man/3/explain_fwrite)** (3)
: Explain **[fwrite](https://linux.die.net/man/3/fwrite)** (3) errors

**[explain_fwrite_or_die](https://linux.die.net/man/3/explain_fwrite_or_die)** (3)
: binary stream output and report errors

**[explain_getaddrinfo](https://linux.die.net/man/3/explain_getaddrinfo)** (3)
: Explain **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) errors

**[explain_getaddrinfo_or_die](https://linux.die.net/man/3/explain_getaddrinfo_or_die)** (3)
: network address and and report errors

**[explain_getc](https://linux.die.net/man/3/explain_getc)** (3)
: Explain **[getc](https://linux.die.net/man/3/getc)** (3) errors

**[explain_getc_or_die](https://linux.die.net/man/3/explain_getc_or_die)** (3)
: input of characters and report errors

**[explain_getchar](https://linux.die.net/man/3/explain_getchar)** (3)
: Explain **[getchar](https://linux.die.net/man/3/getchar)** (3) errors

**[explain_getchar_or_die](https://linux.die.net/man/3/explain_getchar_or_die)** (3)
: input of characters and report errors

**[explain_getcwd](https://linux.die.net/man/3/explain_getcwd)** (3)
: Explain **[getcwd](https://linux.die.net/man/2/getcwd)** (2) errors

**[explain_getdomainname](https://linux.die.net/man/3/explain_getdomainname)** (3)
: Explain **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) errors

**[explain_getdomainname_or_die](https://linux.die.net/man/3/explain_getdomainname_or_die)** (3)
: get domain name and report errors

**[explain_getgroups](https://linux.die.net/man/3/explain_getgroups)** (3)
: Explain **[getgroups](https://linux.die.net/man/2/getgroups)** (2) errors

**[explain_getgroups_or_die](https://linux.die.net/man/3/explain_getgroups_or_die)** (3)
: get list of supplementary group IDs and report errors

**[explain_getcwd_or_die](https://linux.die.net/man/3/explain_getcwd_or_die)** (3)
: Get current working directory and report errors

**[explain_gethostname](https://linux.die.net/man/3/explain_gethostname)** (3)
: Explain **[gethostname](https://linux.die.net/man/2/gethostname)** (2) errors

**[explain_gethostname_or_die](https://linux.die.net/man/3/explain_gethostname_or_die)** (3)
: get hostname and report errors

**[explain_getpeername](https://linux.die.net/man/3/explain_getpeername)** (3)
: Explain **[getpeername](https://linux.die.net/man/2/getpeername)** (2) errors

**[explain_getpeername_or_die](https://linux.die.net/man/3/explain_getpeername_or_die)** (3)
: Execute **[getpeername](https://linux.die.net/man/2/getpeername)** (2) and report errors

**[explain_getpgid](https://linux.die.net/man/3/explain_getpgid)** (3)
: Explain **[getpgid](https://linux.die.net/man/2/getpgid)** (2) errors

**[explain_getpgid_or_die](https://linux.die.net/man/3/explain_getpgid_or_die)** (3)
: get process group and report errors

**[explain_getpgrp](https://linux.die.net/man/3/explain_getpgrp)** (3)
: Explain **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) errors

**[explain_getpgrp_or_die](https://linux.die.net/man/3/explain_getpgrp_or_die)** (3)
: get process group and report errors

**[explain_getrlimit](https://linux.die.net/man/3/explain_getrlimit)** (3)
: Explain **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) errors

**[explain_getrlimit_or_die](https://linux.die.net/man/3/explain_getrlimit_or_die)** (3)
: get resource limits and report errors

**[explain_getsockname](https://linux.die.net/man/3/explain_getsockname)** (3)
: Explain **[getsockname](https://linux.die.net/man/2/getsockname)** (2) errors

**[explain_getsockname_or_die](https://linux.die.net/man/3/explain_getsockname_or_die)** (3)
: Execute **[getsockname](https://linux.die.net/man/2/getsockname)** (2) and report errors

**[explain_getsockopt](https://linux.die.net/man/3/explain_getsockopt)** (3)
: Explain **[getsockopt](https://linux.die.net/man/2/getsockopt)** (2) errors

**[explain_getsockopt_or_die](https://linux.die.net/man/3/explain_getsockopt_or_die)** (3)
: Execute **[getsockopt](https://linux.die.net/man/2/getsockopt)** (2) and report errors

**[explain_gettimeofday](https://linux.die.net/man/3/explain_gettimeofday)** (3)
: Explain **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2) errors

**[explain_gettimeofday_or_die](https://linux.die.net/man/3/explain_gettimeofday_or_die)** (3)
: get time and report errors

**[explain_getw](https://linux.die.net/man/3/explain_getw)** (3)
: Explain **[getw](https://linux.die.net/man/3/getw)** (3) errors

**[explain_getw_or_die](https://linux.die.net/man/3/explain_getw_or_die)** (3)
: input a word (int) and report errors

**[explain_ioctl](https://linux.die.net/man/3/explain_ioctl)** (3)
: Explain **[ioctl](https://linux.die.net/man/2/ioctl)** (2) errors

**[explain_ioctl_or_die](https://linux.die.net/man/3/explain_ioctl_or_die)** (3)
: Execute **[ioctl](https://linux.die.net/man/2/ioctl)** (2) and report errors

**[explain_kill](https://linux.die.net/man/3/explain_kill)** (3)
: Explain **[kill](https://linux.die.net/man/2/kill)** (2) errors

**[explain_kill_or_die](https://linux.die.net/man/3/explain_kill_or_die)** (3)
: send signal to a process and report errors

**[explain_lchown](https://linux.die.net/man/3/explain_lchown)** (3)
: Explain **[lchown](https://linux.die.net/man/2/lchown)** (2) errors

**[explain_lchown_or_die](https://linux.die.net/man/3/explain_lchown_or_die)** (3)
: change ownership of a file and report errors

**[explain_link](https://linux.die.net/man/3/explain_link)** (3)
: Explain **[link](https://linux.die.net/man/2/link)** (2) errors

**[explain_link_or_die](https://linux.die.net/man/3/explain_link_or_die)** (3)
: make a new name for a file and report errors

**[explain_listen](https://linux.die.net/man/3/explain_listen)** (3)
: Explain **[listen](https://linux.die.net/man/2/listen)** (2) errors

**[explain_listen_or_die](https://linux.die.net/man/3/explain_listen_or_die)** (3)
: listen for connections on a socket and report errors

**[explain_lseek](https://linux.die.net/man/3/explain_lseek)** (3)
: Explain **[lseek](https://linux.die.net/man/2/lseek)** (2) errors

**[explain_lseek_or_die](https://linux.die.net/man/3/explain_lseek_or_die)** (3)
: reposition file offset and report errors

**[explain_lstat](https://linux.die.net/man/3/explain_lstat)** (3)
: Explain **[lstat](https://linux.die.net/man/2/lstat)** (2) errors

**[explain_lstat_or_die](https://linux.die.net/man/3/explain_lstat_or_die)** (3)
: get file status and report errors

**[explain_malloc](https://linux.die.net/man/3/explain_malloc)** (3)
: Explain **[malloc](https://linux.die.net/man/3/malloc)** (3) errors

**[explain_malloc_or_die](https://linux.die.net/man/3/explain_malloc_or_die)** (3)
: Execute **[malloc](https://linux.die.net/man/3/malloc)** (3) and report errors

**[explain_mkdir](https://linux.die.net/man/3/explain_mkdir)** (3)
: Explain **[mkdir](https://linux.die.net/man/2/mkdir)** (2) errors

**[explain_mkdir_or_die](https://linux.die.net/man/3/explain_mkdir_or_die)** (3)
: create directory and report errors

**[explain_mkdtemp](https://linux.die.net/man/3/explain_mkdtemp)** (3)
: Explain **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) errors

**[explain_mkdtemp_or_die](https://linux.die.net/man/3/explain_mkdtemp_or_die)** (3)
: create a unique temporary directory and report errors

**[explain_mknod](https://linux.die.net/man/3/explain_mknod)** (3)
: Explain **[mknod](https://linux.die.net/man/2/mknod)** (2) errors

**[explain_mknod_or_die](https://linux.die.net/man/3/explain_mknod_or_die)** (3)
: create a special or ordinary file and report errors

**[explain_mkostemp](https://linux.die.net/man/3/explain_mkostemp)** (3)
: Explain **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) errors

**[explain_mkostemp_or_die](https://linux.die.net/man/3/explain_mkostemp_or_die)** (3)
: create a unique temporary file and report errors

**[explain_mkstemp](https://linux.die.net/man/3/explain_mkstemp)** (3)
: Explain **[mkstemp](https://linux.die.net/man/3/mkstemp)** (3) errors

**[explain_mkstemp_or_die](https://linux.die.net/man/3/explain_mkstemp_or_die)** (3)
: create a unique temporary file and report errors

**[explain_mktemp](https://linux.die.net/man/3/explain_mktemp)** (3)
: Explain **[mktemp](https://linux.die.net/man/3/mktemp)** (3) errors

**[explain_mktemp_or_die](https://linux.die.net/man/3/explain_mktemp_or_die)** (3)
: make a unique temporary filename and report errors

**[explain_mmap](https://linux.die.net/man/3/explain_mmap)** (3)
: Explain **[mmap](https://linux.die.net/man/2/mmap)** (2) errors

**[explain_mmap_or_die](https://linux.die.net/man/3/explain_mmap_or_die)** (3)
: map file or device into memory and report errors

**[explain_munmap](https://linux.die.net/man/3/explain_munmap)** (3)
: Explain **[munmap](https://linux.die.net/man/2/munmap)** (2) errors

**[explain_munmap_or_die](https://linux.die.net/man/3/explain_munmap_or_die)** (3)
: unmap a file or device from memory and report errors

**[explain_nice](https://linux.die.net/man/3/explain_nice)** (3)
: Explain **[nice](https://linux.die.net/man/2/nice)** (2) errors

**[explain_nice_or_die](https://linux.die.net/man/3/explain_nice_or_die)** (3)
: change process priority and report errors

**[explain_open](https://linux.die.net/man/3/explain_open)** (3)
: Explain **[open](https://linux.die.net/man/2/open)** (2) errors

**[explain_open_or_die](https://linux.die.net/man/3/explain_open_or_die)** (3)
: open files and report errors

**[explain_opendir](https://linux.die.net/man/3/explain_opendir)** (3)
: Explain **[opendir](https://linux.die.net/man/3/opendir)** (3) errors

**[explain_opendir_or_die](https://linux.die.net/man/3/explain_opendir_or_die)** (3)
: open a directory and report errors

**[explain_pathconf](https://linux.die.net/man/3/explain_pathconf)** (3)
: Explain **[pathconf](https://linux.die.net/man/3/pathconf)** (3) errors

**[explain_pathconf_or_die](https://linux.die.net/man/3/explain_pathconf_or_die)** (3)
: get configuration values for files and report errors

**[explain_pclose](https://linux.die.net/man/3/explain_pclose)** (3)
: Explain **[pclose](https://linux.die.net/man/3/pclose)** (3) errors

**[explain_pclose_or_die](https://linux.die.net/man/3/explain_pclose_or_die)** (3)
: Execute **[pclose](https://linux.die.net/man/3/pclose)** (3) and report errors

**[explain_pipe](https://linux.die.net/man/3/explain_pipe)** (3)
: Explain **[pipe](https://linux.die.net/man/2/pipe)** (2) errors

**[explain_pipe_or_die](https://linux.die.net/man/3/explain_pipe_or_die)** (3)
: Execute **[pipe](https://linux.die.net/man/2/pipe)** (2) and report errors

**[explain_poll](https://linux.die.net/man/3/explain_poll)** (3)
: Explain **[poll](https://linux.die.net/man/2/poll)** (2) errors

**[explain_poll_or_die](https://linux.die.net/man/3/explain_poll_or_die)** (3)
: wait for some event on a file descriptor and report errors

**[explain_popen](https://linux.die.net/man/3/explain_popen)** (3)
: Explain **[popen](https://linux.die.net/man/3/popen)** (3) errors

**[explain_popen_or_die](https://linux.die.net/man/3/explain_popen_or_die)** (3)
: Execute **[popen](https://linux.die.net/man/3/popen)** (3) and report errors

**[explain_pread](https://linux.die.net/man/3/explain_pread)** (3)
: Explain **[pread](https://linux.die.net/man/2/pread)** (2) errors

**[explain_pread_or_die](https://linux.die.net/man/3/explain_pread_or_die)** (3)
: read from a file descriptor at a given offset and report errors

**[explain_printf](https://linux.die.net/man/3/explain_printf)** (3)
: Explain **[printf](https://linux.die.net/man/3/printf)** (3) errors

**[explain_printf_or_die](https://linux.die.net/man/3/explain_printf_or_die)** (3)
: formatted output conversion and report errors

**[explain_ptrace](https://linux.die.net/man/3/explain_ptrace)** (3)
: Explain **[ptrace](https://linux.die.net/man/2/ptrace)** (2) errors

**[explain_ptrace_or_die](https://linux.die.net/man/3/explain_ptrace_or_die)** (3)
: process trace and report errors

**[explain_putc](https://linux.die.net/man/3/explain_putc)** (3)
: Explain **[putc](https://linux.die.net/man/3/putc)** (3) errors

**[explain_putc_or_die](https://linux.die.net/man/3/explain_putc_or_die)** (3)
: output of characters and report errors

**[explain_putchar](https://linux.die.net/man/3/explain_putchar)** (3)
: Explain **[putchar](https://linux.die.net/man/3/putchar)** (3) errors

**[explain_putchar_or_die](https://linux.die.net/man/3/explain_putchar_or_die)** (3)
: output of characters and report errors

**[explain_putenv](https://linux.die.net/man/3/explain_putenv)** (3)
: Explain **[putenv](https://linux.die.net/man/3/putenv)** (3) errors

**[explain_putenv_or_die](https://linux.die.net/man/3/explain_putenv_or_die)** (3)
: change or add an environment variable and report errors

**[explain_puts](https://linux.die.net/man/3/explain_puts)** (3)
: Explain **[puts](https://linux.die.net/man/3/puts)** (3) errors

**[explain_puts_or_die](https://linux.die.net/man/3/explain_puts_or_die)** (3)
: write a string and a trailing newline to stdout and report errors

**[explain_putw](https://linux.die.net/man/3/explain_putw)** (3)
: Explain **[putw](https://linux.die.net/man/3/putw)** (3) errors

**[explain_putw_or_die](https://linux.die.net/man/3/explain_putw_or_die)** (3)
: output a word (int) and report errors

**[explain_pwrite](https://linux.die.net/man/3/explain_pwrite)** (3)
: Explain **[pwrite](https://linux.die.net/man/2/pwrite)** (2) errors

**[explain_pwrite_or_die](https://linux.die.net/man/3/explain_pwrite_or_die)** (3)
: write to a file descriptor at a given offset and report errors

**[explain_raise](https://linux.die.net/man/3/explain_raise)** (3)
: Explain **[raise](https://linux.die.net/man/3/raise)** (3) errors

**[explain_raise_or_die](https://linux.die.net/man/3/explain_raise_or_die)** (3)
: send a signal to the caller and report errors

**[explain_read](https://linux.die.net/man/3/explain_read)** (3)
: Explain **[read](https://linux.die.net/man/2/read)** (2) errors

**[explain_read_or_die](https://linux.die.net/man/3/explain_read_or_die)** (3)
: read from a file descriptor and report errors

**[explain_readdir](https://linux.die.net/man/3/explain_readdir)** (3)
: Explain **[readdir](https://linux.die.net/man/3/readdir)** (3) errors

**[explain_readdir_or_die](https://linux.die.net/man/3/explain_readdir_or_die)** (3)
: read a directory and report errors

**[explain_readlink](https://linux.die.net/man/3/explain_readlink)** (3)
: Explain **[readlink](https://linux.die.net/man/2/readlink)** (2) errors

**[explain_readlink_or_die](https://linux.die.net/man/3/explain_readlink_or_die)** (3)
: read value of a symbolic link and report errors

**[explain_readv](https://linux.die.net/man/3/explain_readv)** (3)
: Explain **[readv](https://linux.die.net/man/2/readv)** (2) errors

**[explain_readv_or_die](https://linux.die.net/man/3/explain_readv_or_die)** (3)
: read data into multiple buffers and report errors

**[explain_realloc](https://linux.die.net/man/3/explain_realloc)** (3)
: Explain **[realloc](https://linux.die.net/man/3/realloc)** (3) errors

**[explain_realloc_or_die](https://linux.die.net/man/3/explain_realloc_or_die)** (3)
: Execute **[realloc](https://linux.die.net/man/3/realloc)** (3) and report errors

**[explain_realpath](https://linux.die.net/man/3/explain_realpath)** (3)
: Explain **[realpath](https://linux.die.net/man/3/realpath)** (3) errors

**[explain_realpath_or_die](https://linux.die.net/man/3/explain_realpath_or_die)** (3)
: return the canonicalized absolute pathname and report errors

**[explain_rename](https://linux.die.net/man/3/explain_rename)** (3)
: Explain **[rename](https://linux.die.net/man/2/rename)** (2) errors

**[explain_rename_or_die](https://linux.die.net/man/3/explain_rename_or_die)** (3)
: change the name or location of a file and report errors

**[explain_rmdir](https://linux.die.net/man/3/explain_rmdir)** (3)
: Explain **[rmdir](https://linux.die.net/man/2/rmdir)** (2) errors

**[explain_rmdir_or_die](https://linux.die.net/man/3/explain_rmdir_or_die)** (3)
: delete a directory and report errors

**[explain_select](https://linux.die.net/man/3/explain_select)** (3)
: Explain **[select](https://linux.die.net/man/2/select)** (2) errors

**[explain_select_or_die](https://linux.die.net/man/3/explain_select_or_die)** (3)
: execute **[select](https://linux.die.net/man/2/select)** (2) and report errors

**[explain_setbuf](https://linux.die.net/man/3/explain_setbuf)** (3)
: Explain **[setbuf](https://linux.die.net/man/3/setbuf)** (3) errors

**[explain_setbuffer](https://linux.die.net/man/3/explain_setbuffer)** (3)
: Explain **[setbuffer](https://linux.die.net/man/3/setbuffer)** (3) errors

**[explain_setbuffer_or_die](https://linux.die.net/man/3/explain_setbuffer_or_die)** (3)
: stream buffering operations and report errors

**[explain_setbuf_or_die](https://linux.die.net/man/3/explain_setbuf_or_die)** (3)
: set stream buffer and report errors

**[explain_setdomainname](https://linux.die.net/man/3/explain_setdomainname)** (3)
: Explain **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) errors

**[explain_setdomainname_or_die](https://linux.die.net/man/3/explain_setdomainname_or_die)** (3)
: set domain name and report errors

**[explain_setenv](https://linux.die.net/man/3/explain_setenv)** (3)
: Explain **[setenv](https://linux.die.net/man/3/setenv)** (3) errors

**[explain_setenv_or_die](https://linux.die.net/man/3/explain_setenv_or_die)** (3)
: change or add an environment variable and report errors

**[explain_setgroups](https://linux.die.net/man/3/explain_setgroups)** (3)
: Explain **[setgroups](https://linux.die.net/man/2/setgroups)** (2) errors

**[explain_setgroups_or_die](https://linux.die.net/man/3/explain_setgroups_or_die)** (3)
: get list of supplementary group IDs and report errors

**[explain_sethostname](https://linux.die.net/man/3/explain_sethostname)** (3)
: Explain **[sethostname](https://linux.die.net/man/2/sethostname)** (2) errors

**[explain_sethostname_or_die](https://linux.die.net/man/3/explain_sethostname_or_die)** (3)
: set hostname and report errors

**[explain_setlinebuf](https://linux.die.net/man/3/explain_setlinebuf)** (3)
: Explain **[setlinebuf](https://linux.die.net/man/3/setlinebuf)** (3) errors

**[explain_setlinebuf_or_die](https://linux.die.net/man/3/explain_setlinebuf_or_die)** (3)
: stream buffering operations and report errors

**[explain_setpgid](https://linux.die.net/man/3/explain_setpgid)** (3)
: Explain **[setpgid](https://linux.die.net/man/2/setpgid)** (2) errors

**[explain_setpgid_or_die](https://linux.die.net/man/3/explain_setpgid_or_die)** (3)
: set process group and report errors

**[explain_setpgrp](https://linux.die.net/man/3/explain_setpgrp)** (3)
: Explain **[setpgrp](https://linux.die.net/man/2/setpgrp)** (2) errors

**[explain_setpgrp_or_die](https://linux.die.net/man/3/explain_setpgrp_or_die)** (3)
: set process group and report errors

**[explain_setsid](https://linux.die.net/man/3/explain_setsid)** (3)
: Explain **[setsid](https://linux.die.net/man/2/setsid)** (2) errors

**[explain_setsid_or_die](https://linux.die.net/man/3/explain_setsid_or_die)** (3)
: creates a session and sets the process group ID and report errors

**[explain_setsockopt](https://linux.die.net/man/3/explain_setsockopt)** (3)
: Explain **[setsockopt](https://linux.die.net/man/2/setsockopt)** (2) errors

**[explain_setsockopt_or_die](https://linux.die.net/man/3/explain_setsockopt_or_die)** (3)
: execute **[setsockopt](https://linux.die.net/man/2/setsockopt)** (2) and report errors

**[explain_setvbuf](https://linux.die.net/man/3/explain_setvbuf)** (3)
: Explain **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) errors

**[explain_setvbuf_or_die](https://linux.die.net/man/3/explain_setvbuf_or_die)** (3)
: stream buffering operations and report errors

**[explain_shmat](https://linux.die.net/man/3/explain_shmat)** (3)
: Explain **[shmat](https://linux.die.net/man/2/shmat)** (2) errors

**[explain_shmat_or_die](https://linux.die.net/man/3/explain_shmat_or_die)** (3)
: shared memory attach and report errors

**[explain_shmctl](https://linux.die.net/man/3/explain_shmctl)** (3)
: Explain **[shmctl](https://linux.die.net/man/2/shmctl)** (2) errors

**[explain_shmctl_or_die](https://linux.die.net/man/3/explain_shmctl_or_die)** (3)
: shared memory control and report errors

**[explain_signalfd](https://linux.die.net/man/3/explain_signalfd)** (3)
: Explain **[signalfd](https://linux.die.net/man/2/signalfd)** (2) errors

**[explain_signalfd_or_die](https://linux.die.net/man/3/explain_signalfd_or_die)** (3)
: create a file descriptor for accepting signals and report errors

**[explain_socket](https://linux.die.net/man/3/explain_socket)** (3)
: Explain **[socket](https://linux.die.net/man/2/socket)** (2) errors

**[explain_socket_or_die](https://linux.die.net/man/3/explain_socket_or_die)** (3)
: create an endpoint for communication and report errors

**[explain_socketpair](https://linux.die.net/man/3/explain_socketpair)** (3)
: Explain **[socketpair](https://linux.die.net/man/2/socketpair)** (2) errors

**[explain_socketpair_or_die](https://linux.die.net/man/3/explain_socketpair_or_die)** (3)
: create a pair of connected sockets and report errors

**[explain_sprintf](https://linux.die.net/man/3/explain_sprintf)** (3)
: Explain **[sprintf](https://linux.die.net/man/3/sprintf)** (3) errors

**[explain_sprintf_or_die](https://linux.die.net/man/3/explain_sprintf_or_die)** (3)
: formatted output conversion and report errors

**[explain_stat](https://linux.die.net/man/3/explain_stat)** (3)
: Explain **[stat](https://linux.die.net/man/2/stat)** (2) errors

**[explain_statfs](https://linux.die.net/man/3/explain_statfs)** (3)
: Explain **[statfs](https://linux.die.net/man/2/statfs)** (2) errors

**[explain_statfs_or_die](https://linux.die.net/man/3/explain_statfs_or_die)** (3)
: get file system statistics and report errors

**[explain_statvfs](https://linux.die.net/man/3/explain_statvfs)** (3)
: Explain **[statvfs](https://linux.die.net/man/2/statvfs)** (2) errors

**[explain_statvfs_or_die](https://linux.die.net/man/3/explain_statvfs_or_die)** (3)
: get file system statistics and report errors

**[explain_stime](https://linux.die.net/man/3/explain_stime)** (3)
: Explain **[stime](https://linux.die.net/man/2/stime)** (2) errors

**[explain_stime_or_die](https://linux.die.net/man/3/explain_stime_or_die)** (3)
: set system time and report errors

**[explain_strdup](https://linux.die.net/man/3/explain_strdup)** (3)
: Explain **[strdup](https://linux.die.net/man/3/strdup)** (3) errors

**[explain_strdup_or_die](https://linux.die.net/man/3/explain_strdup_or_die)** (3)
: duplicate a string and report errors

**[explain_strndup](https://linux.die.net/man/3/explain_strndup)** (3)
: Explain **[strndup](https://linux.die.net/man/3/strndup)** (3) errors

**[explain_strndup_or_die](https://linux.die.net/man/3/explain_strndup_or_die)** (3)
: duplicate a string and report errors

**[explain_strtod](https://linux.die.net/man/3/explain_strtod)** (3)
: Explain **[strtod](https://linux.die.net/man/3/strtod)** (3) errors

**[explain_strtod_or_die](https://linux.die.net/man/3/explain_strtod_or_die)** (3)
: convert string to floating-point number and report errors

**[explain_strtof](https://linux.die.net/man/3/explain_strtof)** (3)
: Explain **[strtof](https://linux.die.net/man/3/strtof)** (3) errors

**[explain_strtof_or_die](https://linux.die.net/man/3/explain_strtof_or_die)** (3)
: convert string to floating-point number and report errors

**[explain_strtol](https://linux.die.net/man/3/explain_strtol)** (3)
: Explain **[strtol](https://linux.die.net/man/3/strtol)** (3) errors

**[explain_strtol_or_die](https://linux.die.net/man/3/explain_strtol_or_die)** (3)
: convert a string to a long integer and report errors

**[explain_strtold](https://linux.die.net/man/3/explain_strtold)** (3)
: Explain **[strtold](https://linux.die.net/man/3/strtold)** (3) errors

**[explain_strtold_or_die](https://linux.die.net/man/3/explain_strtold_or_die)** (3)
: convert string to floating-point number and report errors

**[explain_strtoll](https://linux.die.net/man/3/explain_strtoll)** (3)
: Explain **[strtoll](https://linux.die.net/man/3/strtoll)** (3) errors

**[explain_strtoll_or_die](https://linux.die.net/man/3/explain_strtoll_or_die)** (3)
: convert a string to a long long integer and report errors

**[explain_strtoul](https://linux.die.net/man/3/explain_strtoul)** (3)
: Explain **[strtoul](https://linux.die.net/man/3/strtoul)** (3) errors

**[explain_strtoul_or_die](https://linux.die.net/man/3/explain_strtoul_or_die)** (3)
: convert a string to a long long integer and report errors

**[explain_strtoull](https://linux.die.net/man/3/explain_strtoull)** (3)
: Explain **[strtoull](https://linux.die.net/man/3/strtoull)** (3) errors

**[explain_strtoull_or_die](https://linux.die.net/man/3/explain_strtoull_or_die)** (3)
: convert a string to an unsigned long long integer and report errors

**[explain_symlink](https://linux.die.net/man/3/explain_symlink)** (3)
: Explain **[symlink](https://linux.die.net/man/2/symlink)** (2) errors

**[explain_symlink_or_die](https://linux.die.net/man/3/explain_symlink_or_die)** (3)
: make a new name for a file and report errors

**[explain_system](https://linux.die.net/man/3/explain_system)** (3)
: Explain **[system](https://linux.die.net/man/3/system)** (3) errors

**[explain_system_or_die](https://linux.die.net/man/3/explain_system_or_die)** (3)
: execute a shell command and report errors

**[explain_tcdrain](https://linux.die.net/man/3/explain_tcdrain)** (3)
: Explain **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) errors

**[explain_tcdrain_or_die](https://linux.die.net/man/3/explain_tcdrain_or_die)** (3)
: Execute **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) and report errors

**[explain_tcflow](https://linux.die.net/man/3/explain_tcflow)** (3)
: Explain **[tcflow](https://linux.die.net/man/3/tcflow)** (3) errors

**[explain_tcflow_or_die](https://linux.die.net/man/3/explain_tcflow_or_die)** (3)
: Execute **[tcflow](https://linux.die.net/man/3/tcflow)** (3) and report errors

**[explain_tcflush](https://linux.die.net/man/3/explain_tcflush)** (3)
: Explain **[tcflush](https://linux.die.net/man/3/tcflush)** (3) errors

**[explain_tcflush_or_die](https://linux.die.net/man/3/explain_tcflush_or_die)** (3)
: discard terminal data and report errors

**[explain_tcgetattr](https://linux.die.net/man/3/explain_tcgetattr)** (3)
: Explain **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) errors

**[explain_tcgetattr_or_die](https://linux.die.net/man/3/explain_tcgetattr_or_die)** (3)
: get terminal parameters and report errors

**[explain_tcsendbreak](https://linux.die.net/man/3/explain_tcsendbreak)** (3)
: Explain **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) errors

**[explain_tcsendbreak_or_die](https://linux.die.net/man/3/explain_tcsendbreak_or_die)** (3)
: send terminal line break and report errors

**[explain_tcsetattr](https://linux.die.net/man/3/explain_tcsetattr)** (3)
: Explain **[tcsetattr](https://linux.die.net/man/3/tcsetattr)** (3) errors

**[explain_tcsetattr_or_die](https://linux.die.net/man/3/explain_tcsetattr_or_die)** (3)
: set terminal attributes and report errors

**[explain_telldir](https://linux.die.net/man/3/explain_telldir)** (3)
: Explain **[telldir](https://linux.die.net/man/3/telldir)** (3) errors

**[explain_telldir_or_die](https://linux.die.net/man/3/explain_telldir_or_die)** (3)
: return current location in directory stream and report errors

**[explain_tempnam](https://linux.die.net/man/3/explain_tempnam)** (3)
: Explain **[tempnam](https://linux.die.net/man/3/tempnam)** (3) errors

**[explain_tempnam_or_die](https://linux.die.net/man/3/explain_tempnam_or_die)** (3)
: create a name for a temporary file and report errors

**[explain_time](https://linux.die.net/man/3/explain_time)** (3)
: Explain **[time](https://linux.die.net/man/2/time)** (2) errors

**[explain_time_or_die](https://linux.die.net/man/3/explain_time_or_die)** (3)
: get time in seconds and report errors

**[explain_timerfd_create](https://linux.die.net/man/3/explain_timerfd_create)** (3)
: Explain **[timerfd_create](https://linux.die.net/man/2/timerfd_create)** (2) errors

**[explain_timerfd_create_or_die](https://linux.die.net/man/3/explain_timerfd_create_or_die)** (3)
: timers that notify via file descriptors and report errors

**[explain_tmpfile](https://linux.die.net/man/3/explain_tmpfile)** (3)
: Explain **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3) errors

**[explain_tmpfile_or_die](https://linux.die.net/man/3/explain_tmpfile_or_die)** (3)
: create a temporary file and report errors

**[explain_tmpnam](https://linux.die.net/man/3/explain_tmpnam)** (3)
: Explain **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3) errors

**[explain_tmpnam_or_die](https://linux.die.net/man/3/explain_tmpnam_or_die)** (3)
: create a name for a temporary file and report errors

**[explain_truncate](https://linux.die.net/man/3/explain_truncate)** (3)
: Explain **[truncate](https://linux.die.net/man/2/truncate)** (2) errors

**[explain_truncate_or_die](https://linux.die.net/man/3/explain_truncate_or_die)** (3)
: truncate a file to a specified length and report errors

**[explain_ungetc](https://linux.die.net/man/3/explain_ungetc)** (3)
: Explain **[ungetc](https://linux.die.net/man/3/ungetc)** (3) errors

**[explain_ungetc_or_die](https://linux.die.net/man/3/explain_ungetc_or_die)** (3)
: push a character back to a stream and report errors

**[explain_unlink](https://linux.die.net/man/3/explain_unlink)** (3)
: Explain **[unlink](https://linux.die.net/man/2/unlink)** (2) errors

**[explain_unlink_or_die](https://linux.die.net/man/3/explain_unlink_or_die)** (3)
: delete a file and report errors

**[explain_unsetenv](https://linux.die.net/man/3/explain_unsetenv)** (3)
: Explain **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3) errors

**[explain_unsetenv_or_die](https://linux.die.net/man/3/explain_unsetenv_or_die)** (3)
: remove an environment variable and report errors

**[explain_ustat](https://linux.die.net/man/3/explain_ustat)** (3)
: Explain **[ustat](https://linux.die.net/man/2/ustat)** (2) errors

**[explain_ustat_or_die](https://linux.die.net/man/3/explain_ustat_or_die)** (3)
: get file system statistics and report errors

**[explain_utime](https://linux.die.net/man/3/explain_utime)** (3)
: Explain **[utime](https://linux.die.net/man/2/utime)** (2) errors

**[explain_utime_or_die](https://linux.die.net/man/3/explain_utime_or_die)** (3)
: change file last access and modification times and report errors

**[explain_utimes](https://linux.die.net/man/3/explain_utimes)** (3)
: Explain **[utimes](https://linux.die.net/man/2/utimes)** (2) errors

**[explain_utimes_or_die](https://linux.die.net/man/3/explain_utimes_or_die)** (3)
: change file last access and modification times and report errors

**[explain_vfork](https://linux.die.net/man/3/explain_vfork)** (3)
: Explain **[vfork](https://linux.die.net/man/2/vfork)** (2) errors

**[explain_vfork_or_die](https://linux.die.net/man/3/explain_vfork_or_die)** (3)
: create a child process and block parent and report errors

**[explain_vfprintf](https://linux.die.net/man/3/explain_vfprintf)** (3)
: Explain **[vfprintf](https://linux.die.net/man/3/vfprintf)** (3) errors

**[explain_vfprintf_or_die](https://linux.die.net/man/3/explain_vfprintf_or_die)** (3)
: formatted output conversion and report errors

**[explain_vprintf](https://linux.die.net/man/3/explain_vprintf)** (3)
: Explain **[vprintf](https://linux.die.net/man/3/vprintf)** (3) errors

**[explain_vprintf_or_die](https://linux.die.net/man/3/explain_vprintf_or_die)** (3)
: formatted output conversion and report errors

**[explain_vsnprintf](https://linux.die.net/man/3/explain_vsnprintf)** (3)
: Explain **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) errors

**[explain_vsnprintf_or_die](https://linux.die.net/man/3/explain_vsnprintf_or_die)** (3)
: formatted output conversion and report errors

**[explain_snprintf](https://linux.die.net/man/3/explain_snprintf)** (3)
: Explain **[snprintf](https://linux.die.net/man/3/snprintf)** (3) errors

**[explain_snprintf_or_die](https://linux.die.net/man/3/explain_snprintf_or_die)** (3)
: formatted output conversion and report errors

**[explain_vsprintf](https://linux.die.net/man/3/explain_vsprintf)** (3)
: Explain **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3) errors

**[explain_vsprintf_or_die](https://linux.die.net/man/3/explain_vsprintf_or_die)** (3)
: formatted output conversion and report errors

**[explain_wait](https://linux.die.net/man/3/explain_wait)** (3)
: Explain **[wait](https://linux.die.net/man/2/wait)** (2) errors

**[explain_wait_or_die](https://linux.die.net/man/3/explain_wait_or_die)** (3)
: wait for process to change state and report errors

**[explain_wait3](https://linux.die.net/man/3/explain_wait3)** (3)
: Explain **[wait3](https://linux.die.net/man/2/wait3)** (2) errors

**[explain_wait3_or_die](https://linux.die.net/man/3/explain_wait3_or_die)** (3)
: wait for process to change state and report errors

**[explain_wait4](https://linux.die.net/man/3/explain_wait4)** (3)
: Explain **[wait4](https://linux.die.net/man/2/wait4)** (2) errors

**[explain_wait4_or_die](https://linux.die.net/man/3/explain_wait4_or_die)** (3)
: wait for process to change state and report errors

**[explain_waitpid](https://linux.die.net/man/3/explain_waitpid)** (3)
: Explain **[waitpid](https://linux.die.net/man/2/waitpid)** (2) errors

**[explain_waitpid_or_die](https://linux.die.net/man/3/explain_waitpid_or_die)** (3)
: wait for process to change state and report errors

**[explain_write](https://linux.die.net/man/3/explain_write)** (3)
: Explain **[write](https://linux.die.net/man/2/write)** (2) errors

**[explain_write_or_die](https://linux.die.net/man/3/explain_write_or_die)** (3)
: write to a file descriptor and report errors

**[explain_writev](https://linux.die.net/man/3/explain_writev)** (3)
: Explain **[writev](https://linux.die.net/man/2/writev)** (2) errors

**[explain_writev_or_die](https://linux.die.net/man/3/explain_writev_or_die)** (3)
: write data from multiple buffers and report errors

There are plans for additional coverage. This list is expected to expand in later releases of this library.

## See Also

**[errno](https://linux.die.net/man/3/errno)** (3)

: number of last error

**[perror](https://linux.die.net/man/3/perror)** (3)
: print a system error message

**[strerror](https://linux.die.net/man/3/strerror)** (3)
: return string describing error number

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Author

Written by Peter Miller <[pmiller@opensource.org.au](mailto:pmiller@opensource.org.au)>

## Referenced By

**[explain_output](https://linux.die.net/man/3/explain_output)** (3)