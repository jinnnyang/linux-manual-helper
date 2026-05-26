---
title: ltsp-chroot(8) - Linux man page
source: "https://linux.die.net/man/8/ltsp-chroot"
---

# ltsp-chroot(8) - Linux man page

## Name

ltsp-chroot - Chroots into a specific LTSP thin client chroot

## Synopsis

**ltsp-chroot** <options>

## Description

**ltsp-chroot** chroots into a specified LTSP chroot. Optional arguments can be provided to customize the chroot location as well as extra mounts. If present, default arguments will be read from the configuration file /etc/ltsp/ltsp-chroot.conf, and overwritten with used command line options.

## Options

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CNkbZ26oCarC8C-KQtdEP2tjruAHJyrKEhwGS5u3S7xSkkLG1_g4QASCHifUBYInrxYT0E6AB7LPywAHIAQKoAwHIA8kEqgTcAU_Qi7sUPgUyUEMb3TfkFo7vyhYSjxBMyTQyEW0Gb2LKnEY-VhC7yvSTwrFPBPldA-3CQw35SUge3S9NlcJByONfGLOR9QL-2mHrrZ68ecEGtVTBjMF99faDKNDBRzRBHaE2tcXkKvcEodowa2A77TgOEpv0QV7QT7LfQLvGWvlnThLemDXAqWvtJRffDfAUm6P2cJDCuTAtruBbDYDEfY7akl7AbXEqWn3c7XFzsG04hyx2JNbI3EIHEOuzHmuicxltLudndFixxkRV2ba0iLGjCgG4A8UbGS3vyYnABMK3lPvHBYgF2K3n_1agBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliYnLic87KUA7EJVqm4zBkGu5iACgGYCwHICwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwj0m7yc87KUAxViSC0EHVrsGhfwDQKIDgnYEw3QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA4FTlQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8JW8nPOylAMVYkgtBB1a7BoXEAEYASAAEgK-TfD_BwE&num=1&cid=CAQS6QEABaugfc0F2gIs-OSTmVJaTyTc1jAyBE0tKT_UXArHO7NqDeiFql9xVbbZ_rzL2sZmYnO_jP_c4z32RS9ekn6P6JOKzpriFAo5H2k2XTwZicgEwFfYFyfkuartFiWtdMf9MQN0cIPidTrKC-rDmw57suLPmewCL3qPHFqIi5rTVvrWWGMRSoMYBHfaF08xVdtp8EU1QYotqBM4fpErako44oBVQCl3lP7bU9-zEsX7EhOG9Teba0x5nIsNFzLVveVGIZwnbwpaMTT99efl2KLTQmCom7S711XraKtJN85-MW9hVfMpBXCWfhgB&sig=AOD64_0EpsBxITFSg_Y7hIEzqMLf_qdtJg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191115893698%26utm_campaign%3D23353480920%26utm_content%3D799220720623%26utm_term%3Dpt%2520token%2520122%25204%252080559%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23353480920%26gclid%3DEAIaIQobChMI8JW8nPOylAMVYkgtBB1a7BoXEAEYASAAEgK-TfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU7T5rZvX4CK61oE4ARfS_1mpcm0GU6866-UWNcpz0oa_yl-ASNnepKQ57TX_jdAV7IKfnSHeVN1rSNnGg6rk0ZlEsFSunm7eWkVdPdOpHIUQxl42UJBKXKXy-K9GAH41Do2dJXCPFSj9rzB2w62Al-NPh4Bcf79V3i3hFCqJYOFgYy0ItptxWpxyf-EGKzPAeRUpWk2smR_W0o8_A_vw--YJ4yDtcTHafBwaI_K7QpnOYw4X9-WWiNy94DgWXFhcWIldWC31y9Oacu8eceRPoKqW6lj3kANG9HJ7ThZqBEV7G7n7yUttICo9bJAoi4dtUfk1TH_Duu8U4RCQ0LH891pdQ9fHJyLaASbNHkavtAFENaUawWDk3s9p0saWLRKyY9Ml4bGMCis4laMGnfmFch81TwzrQQelx-FlCyFLV28EbDBGbY6l315RVj-ynbaFt0VbzmIFErFv8Wtsy56PagnoZVFr--J8z45XDSTeZ3gPx-ZJJ-J2R_JcEsDIr0h-_mtlVlBx-5dch3X_As6CBWCvV6HY0oeEGhTjrZZnU-d14C_aH-h1vlS1YdA0D6vAGAxCX_o-VlswIPhq9GVLe2rUanXfIFrT_cYSEoa_z8frpTPqBiqA3bIO3VXme66sziKIpdg2x778hR7wIF4JQqTRauT9pd_XYMcN4GltDqOBxjnVhmFBkFQVYBWcGQfpFRhUtLn7rl7JM0yzg2KNyCiBSYWyPQcYfmiwBqtOJX2ndgO_RJr9jHgdStc-hBtSQ0At2qbrGWW67H-Cs91AdISmVfvv1VHZMJaSSkW9SVijxmF1J2a82wpc2mvwxox_E9If20EA4It7uKmm7qeronA82b9LWZPFV3zEgR98d0GZddchUwUzhPHn16ESygT5QoY6BWFWIUDyNhRX4ZIbDbgRO7IZGUoyjYSgxl2YCgwxb-aH0BOzKI1svNF1ee4DU6HYBnsTzKNZa-l1552Vuen8395hZkjXhId02NElQykNmexu7XYh8Pf9yS5Ug_ZGBPlc0JnXvRx-XvUno-uZOK2Pr0Ov3HeTkbwjq1xbs5OIzvXCJgCrRUj_C4L06A5CG8TtBZSMChoylP-_MoJKHG5CADrKHS9Y6Vg2FmwpWHr-Lb4fqFALBMgFj9-N8LqCkLUFPLPpnXwH19SUDQ5fqZxYzEd2HFx_DDBW7q1sNrFz5niCyfv1GEwUdX9YiXdyKbDutrDK_vUYVaLw3KVw7yPT5eXFRtoqI10fQUVFAbbgSpADPJQmC7yITPAbphYquTIANzthIldg5dz_emSkjQtVqrZBG_dU_jlkrtQgOx43HRn8-bv6zdB6rbgVKPYUDliRvCN1hLlQ6nJuaImhqmlVGmZq41jZSLTVqmRP94fDcptYDG5JqFN9fl4RLBS5eeIx5u3fp9SlsDxwwA9x9dJhfSAXZJHO9pBeD3TPdw3VDXXfo5npoUencXdX4ltyFqvlScbnyaqLjep6XhC43QTa6pgjdEQeWkOrZtcS-KHZ_30pJFqY8USPty_NHbIjkVF3eYTRrk9q1hYRaeA6TYGmbXDWN9xmx-OlHqkPgy6rEF_Imfm3jtcHBAKNYB7_7TaJzdUwSoZIwrVP6cdjVzL0jqe7I-uMCbWHaapNEY_J-fQgYqIWw3nNR9dAIOi5dnxP_T5D414-IMKq0bSubd2pHiza1nWmaF7GCYHq4dd7BwqUBJbyDJv7pBHduECb904GAaAbYore5XxR4bTLjQMFUZJavWuHigBL9l9iqNiG9yiLLF0YwoFaIugrSFbZ02xG98gbb1QVdi3K-n59Wmg8jn7BNwoWKj4wAmObPBAtxM67V59naQAx3aRJlwhn83M8rnTiLjo9sn5aKLzVvX8zTrNOz7x71I9ugKqG6fs60l3NxCsXZTgbZVoL9tIpNZiaT9_FezzHle3e_goA1ubRtuWbv0UxV9g5hEAy2uQp-tCJgJ0G0D8_QYZyEuwZucphsfXHjLFIXGW_NZqLHeMI42b0M2w4GcSoApfVAAzlIO5sGredQZ-QpXgXdl11d57g8GUiRyFtRoGuwHZqSeURWNCW7IBMjPMypUxWQ7TDfCc-XqesgKYA8uycUXcNAEzVamj3__vHCiPTVe-To6LGAdsVJpgwtLxAbzXSNjuaEC3Y-WovvCw8pe3BmUXIaY05OVBYaGbLuXeiCpELAqdVJDARlg35UbK5YfQVy6Kne2tInfwCKTgPNmr5wwVlcd-wMEKGE1e7e0qiNvn3H3I_Z_zeIjhQ7ap3oNxb_sikqmF09SqqX21mqUS42mT0vuaDZIERn6r7Wxcm8kFWsX6xjrPgqq0i3m21SGrdd9GVfIXpFE52Q9kbXMIbe3ubzJsUHctWWA5DkzBE3ec2S7g90g3QlqjFTJgnv9hXE84r2MzTZiAPjkmM9iMdTU3FmzuJV-M6CtvG5k3yrL&opi=122715837)

**-a --arch** *arch*
: Sets the architecture of the target chroot. Defaults vary by distribution.

**-b --base** *dir*
: Sets the path of the target chroot. Defaults to /opt/ltsp/.

**-c --mount-package-cache**
: If set, mounts the server package directories to the chroot previous to chrooting. Settings vary by distribution.

**-d --mount-dev**
: If set, mounts the server dev and devpts directories to the chroot previous to chrooting.

**-p --mount-proc**
: If set, mounts the server proc to the chroot previous to chrooting.

**-m --mount-all**
: If set, mounts the proc, dev and package directories to the chroot before chrooting.

**-p --copy-resolv-conf**
: If set, copies the server resolv.conf to the chroot previous to chrooting.

**-h --help**
: Displays the ltsp-chroot help message.

## See Also

*****[ltsp-build-client](https://linux.die.net/man/8/ltsp-build-client)** (8)*** ,

## Availability

**ltsp-chroot** is part of **ltsp** package and the latest versions are available in source form from [https://launchpad.net/products/ltsp](https://launchpad.net/products/ltsp).

## Man Page Author

Wim Muskee <[wimmmuskee@gmail.com](mailto:wimmmuskee@gmail.com)>