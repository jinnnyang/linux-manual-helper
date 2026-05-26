---
title: explain_freopen_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_freopen_or_die"
---

# explain_freopen_or_die(3) - Linux man page

## Name

explain_freopen_or_die - open file and report errors

## Synopsis

#include <libexplain/freopen.h>  
void explain_freopen_or_die(const char *pathname, const char *flags, FILE *fp);

## Description

The explain_freopen_or_die function is used to reopen a file via the **[freopen](https://linux.die.net/man/3/freopen)** (3) system call. On failure it will print an explanation, obtained from the **linexplain_freopen** (3) function, on the standard error stream and then exit.

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_freopen_or_die(pathname, flags, fp);
  ```

*pathname*
: The pathname, exactly as to be passed to the **[freopen](https://linux.die.net/man/3/freopen)** (3) system call.

*flags*

The flags, exactly as to be passed to the **[freopen](https://linux.die.net/man/3/freopen)** (3) system call.

*fp*

The fp, exactly as to be passed to the **[freopen](https://linux.die.net/man/3/freopen)** (3) system call.
Returns:
: Only ever return on success. Never returns on failure.

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Author

Written by Peter Miller <[pmiller@opensource.org.au](mailto:pmiller@opensource.org.au)>

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUZuo9fX2vDLOvMuW-Z2N2FHmqalndwNeQAUngON69h8IQoYalMSbKptHVCSCJRceNcRnQFOwibWiqfGh8o-GdkGAJVEthuIjAfCv05dmmhWs9BQ1CqVqxoSZLRqAjgjOHKZTQ2tPB9Dunm-LuKAwI2Rqt6px6HoKO0vmJTRxFsMo-N1bE7mB1wLx8skVVSHPpyIFTe_gZQmpxyxN5eCzE99OMCwXw8D_8z9Ga3_08qTPYnF9Bnf7E1_nLoAT4WGLnwZKExs1V22o80c2A0GFLpJQxn4O0Y06yvQw-JcIMJiDQgmrYttmsEF4r8WZ7bLkuBWrW5lmanTgZ29ssdFeYA_MDiM5y-qM_3P9r337llfEcrG8RA49vaYNK7EvWpHn6-9N7pDZTX0GYCnQ7ZlwSA3mlo9rYNZeE6ZsTfiDjVudfnmR6EGJY-zH0DfWeQHUyq2LJhjwkfTBIYbRQ8c6Ojxh0GYmQUFkHvA3qNKAhNbQh9k-J4mYmRknyKyQYNxJtGiUrV2-o8loUH9T6z1rei39SuT-btaBMLyrBU8lXP0nMx10kd7ExCiTi9YI9Y9IG31T52MWAln3U13Vc0FiDQVn5M70uxfaIoBGpPizK4Ylu80EWnDVg35sON_7iJGz15DnS5jOwg9w_iWMqIdH10icTun1eLxqvMcnHzPr_uy0Rnvd26RL2XX6nuPMs2rsQtUavO6nqS4az5d_w4onJLDh0y3c9p9pKH3ikZsIFDUTSjitHi1eKpz4OUGMfANCPVQrMP8ZWWEaTcQGuCqcbUCLbwc7pwlUmSKfCoNckA2uukwEH9ZvB9FFq1sAPeQn4DptFusAcpXw44MmYDVTXLJkbDr4SsiHHiqAt-mEi-MvJnkvMHhCf4tp8DE8IGgNsTFKcKnK7jJHDjbOykEY4-F6VeBGblxhMv15Hpd2NyQ6KSOWfvjlRaNCOML96YhFEt-2WkbnleiH5m-C_MZkO4Lc_dOdRkqMz5ZhcVfP4A_l8Si1PotXi5U7zkQnD8RNa5V1FHVbVI83595qnl79KlffxDkoICFBM4pek7zpQY7yEA_j8jUbODjwHo1xHE8qzwiZ14JTxVO8zW4IU3ekhVqycFyKNxjlO8GMJVUwygAEOiDSp_wcz0gae5vSSSOp7Nv2IE9NJInO-z_EhQgYNEwOYSDc_kUNh-c6qpBVBjlvLcVBgF7WVU3dVhMk5b81iizv85O3VN468Kzxsc18X56bYb9_3-5d8ti624bOrro_UGxxuLr_DrbiYrJ_lwK7Kr7h-HXMWGF_4D-ckcRGV40w41f1KkEsS7LFIBCd_vIVjFn6nBZEXmPNfJTGQdVYkdVhVKbSy-fRryC1AB4qdjJKTTsXfGdFx7FdNc7qwNY7mo-oRpfooc9PaY5nn3M-OpVS7sa1v0YaOdzAL6jIl5xfxi9Lwo_bYwVpO1LwSHpVQaopOg21_zhnSbpO5yorBtJXQe9d6GwCnTXofyW89EkgoAmZdnByNObzbSW1o7hxMHImqvIKj8no3ioTpQXh_BmNZCXQxUXawDedUbiaRBRgE5Ed750CvP-4FrOJD5iZa6NwykPJaOdKCdw9dWT9FQ8eZLa5IwxU6uN58JSTNadMeBQ0yDsW71BsfpbxZ2aP5zoZtPLViiwViUS8Vb3-71Vk84-SL9HePVvjzwaK98bc8_htqOdiuxhOf4DriiTkp-fMW1NPF0pKbS4exGBNhPFgw0H6Px-K3W6h4s7kxjp0_UJ9r49yNzyQ4tLJNzdbcH6nrzJBsXoxGxsA-JYay4tWK_q5WfVg4Wdspx-tTRE-vYXDqzpXRg5nIW81gVxAFvSTlbZlKJ4tHGlZgZb4d2ktqag4Xt0qZ1x1ZeEOOGh4FMvQXvv_ckgj7ph6jHP7PkotH7UO4_2iYuPgcgXC6I5VDSbzZnCQhnsaLt4YgziF1ccgdZNFba_MWlY4EBw-pTogQH1rv7x1Z8RNHSrtaO2FvAMLu_KGnP3-KloS4uyVDyROOUDHzMABeaaX4fgf5GyKleUulBQiEUtcnjujTcVJbVqBdJ7hAM5ae3kkonWXxf1YRm9GjRQ1zrchcSz3fDC8C3FEipZNhy7DVyN34kr4wMxrcqdLp1QQHxbVwdhnXI0k4Fo4ywS7jhUZOPDbTB4LygsE9WQ0BiVYytJpTzTLy4V6ycpgjewXRk1AoGn32foMIllQSnwRKeF5aIb9ZL_9PfBBTRB8hae2L18FA5kk0N6gWfJaw5rGSy7bnmFTZtZhKkeE9s4aKh7q6THXF5tcYv4qlvmpivmKhjJBxjOLl6PCJ8zrAWdwrkXn3jdSX_chCoBr9QmeRTX9YZvwwT11FVDTPuRX5cGYAVLADxEKwlVGRT09je7hbULCFGIDj6ZV5QmIOPAJe57_APwCSEH4HtxA4VPYwVIJE18TkIL3H30gnig_teUdWI-OqgVli9-Y_bdLoSAJ20Yi_qeUd8_4dkItxTov1_cWuXoO583Xdy&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRsh0zBXRSyUq0xauafm35eGdCemRxTf7IghqMS5q2qExUQVucqNe7_MuyURbwG7ZpoeZ-ZVMV31D3SZQgmXeqA5bUqPQ)