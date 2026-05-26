---
title: "rpl(1): replace strings in files - Linux man page"
source: "https://linux.die.net/man/1/rpl"
---

# rpl(1) - Linux man page

## Name

**rpl** - replace strings in files

## Synopsis

**rpl** [ **-LhiwbqvsRepfdt** ] [ **-x** *SUFFIX* ] <

```
old_string > <                                                         new_string > <          target_file ... >
```

## Description

Basic usage is to specify two strings and one or more filenames or directories on the command line. The first string is the string to replace, and the second string is the replacement string.

```
-h, --help
```

: 
  A short help text.
  
  **-L, --license**  
  Show the license and exit.
  
  **-x** *SUFFIX*  
  Search only files ending with *SUFFIX* , e.g. ''.txt''. May be specified multiple times.
  
  **-i, --ignore-case**  
  Ignore the case of *old_string* .
  
  **-w, --whole-words**  
  Make *old_string* match only on word boundaries.
  
  **-b, --backup**  
  Move the original files to *filename~* before replacing them.
  
  **-q, --quiet**  
  Quiet mode.
  
  **-v, --verbose**  
  Verbose mode.
  
  **-s, --dry-run**  
  Simulation mode, no files are changed.
  
  **-R, --recursive**  
  Recurse into subdirectories.
  
  **-e, --escape**  
  Expand escape sequences in *old_string* and *new_string* . Examples of escape sequences are '\n' (new-line), '\t' (tab), '\x42' (hexadecimal number 42), '\033' (octal number 033).
  
  **-p, --prompt**  
  Prompt for confirmation before replacing each file.
  
  **-f, --force**  
  Ignore errors when trying to restore permissions and file ownership.
  
  **-d, --keep-times**  
  Keep modification times when replacing files.
  
  **-t, --use-tmpdir**  
  Use a temporary directory for storing temporary files, usually the value of the environment variable TMPDIR. The default is to put temporary files in the same directory as the file being modified.
  
  **-a, --all**  
  Do not ignore files and directories starting with .
  
  ## Implementation Notes

An effort has been made to make the program behave as much as the original **rpl** as necessary. Where it has been possible to make improvements, improvements have been made. This implementation lacks many of the bugs in the original.

## Examples

Replace all occurences of ''F'' (on word boundaries) with ''A'' in all text files under the grades/ directory:

$ rpl -Rwd -x'.txt' 'F' 'A' grades/

## See Also

**[find](https://linux.die.net/man/1/find)** (1), **[sed](https://linux.die.net/man/1/sed)** (1).

## History

This program was written for Debian as a free replacement for the non-free **rpl** program by Joe Laffey.

## Authors

Göran Weinholt <[weinholt@debian.org](mailto:weinholt@debian.org)>.

Debian July 31, 2005 Debian

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX0SE6SXVp3iFduq425qlOU5bBMj3JZcwwJe4TNDc35UAMaEjFJwEb5Z5LR2k3cUs9RkQlNThSO2-kDHOcb0s2XA0OiRVVKB4f4k2WBQfMzH9cY25BmiPRUjkw5CsvleY9jsY8xDP-iW0fxZ-LpkoLZJhE145fwiUNRDttRSOxcg12bUWlBEvQWR_XbIVl99Xts7ebmlftHPQXqXJHCQqK9-_lltFJ2CCb50sdX3jY2CtUSLbOouFWLaV81dp-luSOajwK56d3xivYqiGJWor9kv-nwAquFbrj8gQkFzd0ntXeFCR97EN80_VHIa4nGIS7G-x36x4MY6g7fAmFToKMGHc96lO8qba-gS1t40AJd7WTGXezJJKgMrY3VQTykD2lZfTbSVuElXPaIMW9jqQs2qYmf-RrA3G1w8F0i9WpAeVMteamxJLrDwXhjyvCr0SNmIirM3mCVIHtqnJehjtS-gP1yKBsOwq-aCpNSO5V4Mxe3WqfsL1E075GZlwvRwL4APGTchLOw9QCshG5tV45q_IdYUAkBZbCX_fau0Kgpw2L-9PAj21iNVXEhnv2dEUbSJ7nij-l-trHfq-X139yJCQyGclbaUWyc_Y0wFHbUKhFesTe4PMAds-MaCSFrXNozHWZZQk6cYm-7MksFYR2ZTSFtR6pcfuDbeQtkLWN6GLkJPt7G7mIf_UHlnb9rmk8WMoYnqUtAHmNPqmzrt29o4CdeorxOqGQLoBrFh7IMpOHGDFzQc31-EALMrVlH7drc7O0wC7SyHZt1UDFniKlswMKiZG00bQl3dxfx03JOaVlDYTk-cwXeLo-hl0z7tIMSa2Vzr0yoIYFDoxu1u7HjIf-QQews2wsXBOPZgQ6Dj9yQch3c7v_YjShf7L_wxaQ2YsI7_JFRre8-Joz00Cj2FsS6QYOvrusWih1fX_B_N-b8QvIMTihJvUl7P5PnJ3Kzg9ALefqNbuwR9qmr7Tq1fUf7mUyv9QIRLfEvuelMqh5j3ryqPW1sJzEzPdVUp71YmGzjdUTrOr7NQ8wvVyjhq18GbyuloocU5FSCYgFQwGOTg8H-dXPzR_yKuk1en9z_vEOOBDscLGNv8xLJuDUYGHbFukNb6vZ-3l3D53CAMGrh80ciXok_2LSSl5O04QSFPBQ8y3hb2Mf8H-iZ3wfjPgehelurmVnloEMX-ZmK_FoCfKl9Dgx0Z2j5k1qJzYLzVamliFKLyUxVT5hHR6dpHXYPIjOVKGPcVc8yclg02YWpQnf1o6p0T1Acy5sGh27my7RwuHlRppSR-qHqtn-g35JvNkZFd-5HsQdCEKuUUAuY6bpLihKInfcRvE5pq1eMnOA-4Dil5mwrjKQSX_DF1s5TKvXz6jwAWFXD4rl9T4CnwiXjMAqOnofnDgldwYUs6IXzNTA2OBcNM4LuOYh6TsIAfVsEtG08RGWjkG4t8bgET4wsdhDrDH6BEJCOcMfE6DIG7EfZ4acopHbfjGiLpCWfXQoGRLYpaGSEV07KuQmpiT5Go_RZF3jEkJ_HlzJxwY2prhCk6tZ20jpSB1XLzE2D2EJ-xyYSINXMf81pH5fPC_nETcM8n-LPSqxvJ0vfdeXcZY1Z80yEOnxhOlj0ZMao-hkgRzEwH_bV3pPeY_u0JrBlvkpG4NzXx2W6vC181HRsf9i_brJ2KEN4BGWUJWerluHlgH0tIzMoG66MHAkmBDDs9bCX9_0amj9QI5H4UnsZhi2t--TFgIQ9eG0Lm1RuQysoDDqm5J4F_5cB46CnLhA8FQCWpy-DjAX_hv72iT_x-cVWENWocZmNeWcZ7t8SVjnyVUb79IlWk2-4FRI-NKjooJ0SycGaXrr-81UIewJnOOG7-l_8Kd3qdPr99u8ylpRaGQK4L9kpm-amoFWmoWsQ3tDsCaml8vpVjb1uQlLofeKEPc9OECg6BDOH9sAVJkcyX3PGgtXC1NIIp5fjkU09LbMODLy8zMTAgnHNnJCZxRV7wsbsSW9owHw6FP-7tTcpMu3sYG08wnzdtbOaFfgILXwLbDJDSXDpZ177cDNtuNEPnw2UdaRWwvTrYG9-YKfEJwbz_L8JrcN5mYKQbclRdhMUalvH2_MibYI1xcBdQPdMbHtMH2ksdu_gQxYW6T3S5Q35uEOc65QJ82VkpeX3Kt5UqvwW-U-6_LQaVjbV1uYTYjScgBW2pw792CLHBZSiXiHfaG6YOQi1wPa-pvnYlhuZstl7-tB4Gn_NVOkqTTiVXJIJNKJsvS9--Cp9yI1CAmcJXi2H3bwKWYrMZZ3CMbARd5404gDUHYkdUpWacBan5aH04yVeZ7AJuJPd6aj90uAffe77OImivCsYWqhPbZdFTnkVUGE0FODJxtOkgz1-2fYeczCM7ExTlFaBpxz0iEDINV5yfm5QUSP8gJAI&opi=122715837)Learn moreReplayLearn more