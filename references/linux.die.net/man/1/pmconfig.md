---
title: pmconfig(1) - Linux man page
source: "https://linux.die.net/man/1/pmconfig"
---

# pmconfig(1) - Linux man page

## Name

**pmconfig** - Performance Co-Pilot configuration parameters

## Synopsis

**$PCP_BINADM_DIR/pmconfig** [ **-a** | **-l** ] [ **-s** ] [ *name ...* ]

## Description

**pmconfig** displays the values for some or all configuration parameters of the local Performance Co-Pilot toolkit installation.

It is primarily used in conjunction with the **$PCP_DIR** environment variable to setup scripts running under the Windows operating system, where the filesystem hierarcy is very different to the of Linux/UNIX-based operating systems.

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## See Also

**[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU-TexXX2rrWxqFiMGVtMIDoXk6xRnlHSL8LZYCnrB5cQVep3YIIrbHQLZFoj2YCaVKSNfdzdV47Sg6t-Hxy8Ylw3koJMKkIP8evdUQm1MUJeKNArQNUSq_lMLBiJdVxCoNC_L2v0NLvsKMvAVU6Tob3N-x9_o3hbf1xnaiN_nMaS5An7CkL32iwKpJcJFCDkP3B-hQuj-AVEp-bYPms_snUso-xHKMiDdLuxFQmqleZ7b12nDLiIsQ-h1R1BtuTxrLhnU2IbBJ_mOkvgRxIgVCYnmsWnzRADTDi3fzOqqJ44wXrq9PRtzkfr3ypvs1XyzZdGe-lPYPNKeLD5DVFLHRn9wVK5GrKQRelhxQULjDWepvz4JNzGB3ZbLxPbGMm8vGJseGCJ7T295YVY3t09WjS-iCvYm2ASZq67SEHxpjT86QaA2NCl49qZWv6GHT-Qb3DWndzLMhB-vIEa8BAnk6arGDKKXCj5Ll0gKhllACfu31AOVK9YVEt9mIIu9ez4J_OWJoOyAJq9CkqLZwSyGbivo5aJ78FIbVFi2SsS_1NTgbuOPcILYLVLqvar9glMfHnhStnSeqv8TPT0JXkpkynQUAmtxFJsRa8SfnlKzLa-eRJCk02zRmPd1ZG0WeO0Exo598O5sdhs8m820boSVNR1w11mA_LoKEWthfufiIgokiOy-IVTeoMR0iYkby8QsmSdkiDdpz9qbU-PHa4dgm4UXzHgxRljr0RyDX_yiVaeSOR9-sQwtC1ZcIHkTwq9u9Tk3oC-G1xSNrx--t0dRiMeGmc6YgKOtSFFOViI0ZAVbkeiJ88TANOXx4MaJDEhMCCZrP7Q3K01JR2ZhPOGhvavNOBPOdXVuB-KQ6He4pgx0K2fYCBpXZ_YPx571fLa7p3ordXDTNXJVb4hqRWGcmH_bs6el1N8C-7Wmls9RSW7Re_OiKUUwFt5EggMT8LGObylIPowE1uzdBiDr5ejnoJZZwUAKAqmYQe7UckcZGHnZ9tWw6fV8_KdP9qYY9gGKWxZdg3CoT-gaa5VtlkPDkrl2oNZU3gPkBRSP0RUbp0yUzcGf84U-WHgyclLOpfV1w8FAP2c0YKH6n5DcoLzPdJIkiJFVhh_xDBslHu4cIMYDGqipvNFvB_zEqP2szMySaqZAxI3KTrm7BzuCS4Yg-pfC9LMHboaWDfu-uUDxAvdshcaFr4dvF9SVAUnXIihoTfxjsXcuCnMufh1gxl3qua3s5sVmSNoaSGO_fqPLK0MBToUfJlDqKVLNQD7EDuI_JycGAhrx1qVTGNC89cVsf-wY43pfaWIlOcpfQIOMGFMf84nl4P1GONTEIdjMnPXXUPwrp55C-CjRwgyPcDWelE_XtMOstemMG94VtJDI8xCke9JpIWdbJVe_78-wCRzfClhxYDMWu9KF4ja3znOTAF3NLF4UN861Jf3UM1Wlw3pmXooaYnbkStYXemOVSTA9RlQ4rSSRrVcQ2TW2NexN9g6Zsgqph-gTvEOdOhOP6M_ZwbX4P-TU2Ny4TKa9Tv1UJVgyy_i5OmhT60OxJmd-9oyczJnrQmi7pMSeoOCHv-j5PCFsA954wqJyXMWiVEZQGlqnUWcQK0pD6fOtFqFOpaJjg1-_ICDDERCoEtHqgKnaD-Btdfcs_J7Szj42eZcR0pE0uLG9-GuiYm0CMz2Yv_StFCu_jaMrLMiboUvDETS6fUf_PI7_eSivVR6Vmc5bjCOutFFy4QtOv8zGlC1GwRp0Z-9NhBuwikyCGvGhx0CZ_uX1tgQO4N8qMmpfW2Y9M2YEhCAK-DsaRwKQEvphZhX1NXGFLMVF4eJ8IAvdWCWol8_vYVXDEtdssilw4dvZHuEfP2wKc-acQ0VRG0CfsLANplQWXJWNPP2lRG1i2q3QpKX3wWhmRhdpLruIwY1N3jbkBBRf27uu7kQzjDdUqJxmSivco7oj_52ufPeU7vofDgHbcBOwRCIMOLwb_dfQFOEdQm3I7SYIuTaW5IjvYeE_fjYgp68PRrt2I1Kpe9SM273zD5HYoEhtXjbX28Se8ox_xAyJacr7esmDvgJO4IivQKuEmLVLPsVGzG9oIaoqaxsXRIADUMHBRBPTdNyJvgQq5fGsIfXZzPyQIBXw-i2V5GjpbZ3Se24_jUByu4Wuy0qxPcoLGBu4JkRnvcehKq97hlvGG6kThLqwX6Omc6RfQRehpxCNgvQBj9ZPfgQ7y0XSvAI_d4yHlXHJxyc8NfXf8tb1Xrn0SMBuQ490chzdD_rCI2j0uEebCwqXEz-GDmizVKvTwY5Dv4GSit9QpI1uQ7-pufGNEy1LZGbaWEj15gHB9uauhpuQq5zyLlyUSiXnV7NPmGBN8gi7N6fcGeYNIztgjcbYVTVneHhJb1Uzd9qsoDP4NZyAgPEjpYqa9hm7tGxxA40T_2baqaoNDlirqHDKQHaESK9OyUuvuTAyf0QlnfS9BeGq2jq7o1QfEi_Ce1qWjMuFcf2xLAlpYglqESjPa6wZW&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR0vM2FGxUAqp6PNNvdHbzklN9RUEhc6Wke6GBqqfmEuD-t51rUsGIXC5LpDw-LvlRYQeblsVo7orPICwMubdb7QyOCFA)