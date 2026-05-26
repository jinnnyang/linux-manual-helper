---
title: xtensa-linux-gnu-ranlib(1) - Linux man page
source: "https://linux.die.net/man/1/xtensa-linux-gnu-ranlib"
---

# xtensa-linux-gnu-ranlib(1) - Linux man page

## Name

ranlib - generate index to archive.

## Synopsis

ranlib [ **--plugin** *name* ] [ **-DhHvVt** ] *archive*

## Description

**ranlib** generates an index to the contents of an archive and stores it in the archive. The index lists each symbol defined by a member of an archive that is a relocatable object file.

You may use **nm -s** or **nm --print-armap** to list this index.

An archive with such an index speeds up linking to the library and allows routines in the library to call each other without regard to their placement in the archive.

The GNU **ranlib** program is another form of GNU **ar** ; running **ranlib** is completely equivalent to executing **ar -s** .

## Options

**-h**

**-H**
**--help**
: Show usage information for **ranlib** .

**-v**

**-V**
**--version**
: Show the version number of **ranlib** .

**-D**

Operate in *deterministic* mode. The symbol map archive member's header will show zero for the UID , GID , and timestamp. When this option is used, multiple runs will produce identical output files.
This is the default unless *binutils* was configured with **--enable-deterministic-archives** .
**-t**

Update the timestamp of the symbol map of an archive.

**-U**

Do *not* operate in *deterministic* mode. This is the inverse of the **-D** option, above: the archive index will get actual UID , GID , timestamp, and file mode values.
This is the default unless *binutils* was configured with **--enable-deterministic-archives** .
**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

**[ar](https://linux.die.net/man/1/ar)** (1), **[nm](https://linux.die.net/man/1/nm)** (1), and the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVgKcQGMRKRSlQoMMT_6YYQ1kiJipqa8bKPkX3RkYvuNQTW0X_9Pv1OIVpzTNe9_wgh_iyDFUN5yRK_s9duZZrEyJSHCadkfTL9YXthqQdVlLkvs5JdlFQT8BAH31dSpXaDW128KJRGqU8fJpb_fuWczMroJ68LVHLUeI8A04pTi54dq5NuCuXkkqSlWUzSWtVaVLTZhpNjiK_KXDuTWuSeEhEltkGJH5iXBC_KZZHRvkNxbSRbaZaeUqcJ-uSPAIJXPaeGSDWvA0Xdtvg7zNpel7nyavp5OceQpAgdp9GIXYakjoimZhJnPRKfIoNOEvn6GloKpSxcJIFw3-8lSEwwGVlq6KHcNA-0khBaWIvRizAVtHv8fc4INVEiU0RWLlE8fRTpWrwRcTCAXujK0kK0CkC5pQ_0MLYB6doBnwDYHV9kWHkyeZTfUeaFXThg5cU4qwNVZ8sQZ4nTkB3xtcu-vmF00PJl7OldRlaewSDEMxhq8Zw8FYdB0Y3MXeSz3bw-CVEUf6b6wEl4YRYh1klqhJzzBoRAKRxN-IUYVK2upDDLoIL3Yq87fierTic2AuNFGzrHzKlCuioPVnUtaT9SVniNjdKutaInyFXOuL1-hHGXi6A-L9t_ASsQRbIfU7Y-jLRxVwVwOmiGHv8xDc5JQeHq94FAwGYlyas2bjenDbX48aXnJ3JAvJkC5qAPir10VYSAcE197cw6MeQL3zNYNNj2zMEJDfr2sztoaOSD93wJrVkCNOqY92kZqmN0cG-47qHLfhsEOe9FWM9hGB1jR6oGvFOemorOqqEzP1YjV5UzRmlR3Qyo6_g7FcO5PMHMv25g0ctIyoN5nvLYDYMvMXw_LkTWfnHs9JSmr6DVWhvPBKVkk60IDqlhSbruNaayUgNfB1nEmeJqtmpXchnJM8v22Say8WE22of1wfWmfcp6IOnHGqDRKk473vNP0iIQcEMxRt464uX3YIg8Dt-VuK3jF3m4Jvvf2mwjW2fNw6iW2Y0kYA_RyVSOMe-xwfLUrY_3xJB_N9P0N0xrwMPsbalGvfzMuZ_0tNTMWlgMwzwHZcVqsYKceeVxxC2_JrIdWPCgPSzI1F6Y6OVDBLn1MMCRKyy-BKd33dQDfxoxTsNPWNpjzZHli-fFIb6GqMFFf4jPF-NG_pVJO_G9mMSwagDlPy2o0M9GexR7R4SUStOyOwoHef8aJETDJpiTtN6tYgIAKfYfxgRWj-5K8HiB-v9YFosfIGLCoK-Ag09e-5BNx1zccOl1pk-ywtI3Wk-851GPfR1faTtUMmAHVRnRxmXtdRAFsfJt1MNjnWn4hemgoq0AIkvnfxppmpf4NWfK05OItc6zg8CidmYqR5qjfvuVCR1eCuLhkF6IQoSQ-UKP45LPp1piZPc65sWPX-dpmqSbNSFjfYh784y6OnwvTwklv-k0m7bQQmec66pvctH6YzYGUIPLRW-eDMC-WQ0hyawWksVNGBt7xkMoxThRJk5YB7ht6TQczUHjaguFkX4tj7iS3UI2j5WyKzuImg4ArMxmvQlSxIuSafGkM5M9vF8LIST_PSq33m7pwp3PyNQV3-o-BE97B-fPvZ35DiDmIkYd4o2jsIXyDtiE4g-JLHFmauRajzAz-IhKv-0qqKfW6mD0jDWMHSrOaWvH6NVmcWOuNiQHEFpXRgMwWKSeDbyr8egEmPLUOn_j0ZxgmwlxNVMRnQKuHSNchH512bTqoWBpl13lRNGvhfqMqYS_CS-xR4HH0_de9IybSAIC5Ey__-2UxgoLEwvJVjMFvODZ4y243FtuNYLCcGt1N39XA9qTig5XZR758G6RdAC8b44pc66cnTukMVNkHbi_KsmM8XTS5P4DQyytsySPUWon1iHZyh9Ycgnwqi9P6GIRg01Vc4e_sFst742lBeb942f65w6Ov0LoSf5kPVxj9jsn7WJFuPEGGWWBSh0M9nU-IlTp469hapTpjn_rIhgmN9zejPSatG4vnKMTycvWreRXkq97KgiqL32hB1yjZQli5aIZwe2XLCdjO9qU-bbaVAIZwdViPun9nVCMpmCTdtMblMmNYqtGeLC1FSJR5sOsCeaTTohMZnqcAP5tovazW7DmYCYoa1tkGqsYympXv325DGti2LSeJu5Xsp0l3uucKyrWoQoPPQWjEKWqcY1tGBWK3x0jV_fSGEQEoFTxKlYHiUCtXuS4xdusOfRskeob9rR725P5DqmCF40E8DdQhRzqIbTNJ7F_dl7WnnazsMd3e_WLAsUpsJvyBhTc7KZe-WHALRbcW8dceXzRdrhFzWn5nv93oTvkHPlnvVw5Dyne8lambVPO4EnKi1jeuyWM3rCXpCjpuxhfxD_gsqGLE03KwtpQvMXNMUwpDih5DuJ_KssgLVuD9fp-63lYHAvCpzdYpui9yByVpO0-SgzC2epEN2bSpZmCyfOhA5cCH6F-RVxDUuZiuZwBQ6mGYnx_chiMRqgQa_AgSQL7rYaucl7g7_OMaqjN0hpruf-t&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ2dZvVdu7SMvmUB2jbUZRDzLjYMB8gNVnLQB-xWut0NYPhDnw0bKEYP-5s08BoU-ulbgwEJxgWY7ixmWbbTbm45vExjQ)