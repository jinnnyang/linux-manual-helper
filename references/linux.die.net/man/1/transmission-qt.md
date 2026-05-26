---
title: "transmission-qt(1): bittorrent client - Linux man page"
source: "https://linux.die.net/man/1/transmission-qt"
---

# transmission-qt(1) - Linux man page

## Name

**transmission-qt** - a bittorrent client

## Synopsis

**transmission-qt -h**

**transmission-qt** [ **options** ] [ *torrent-file ...* ]

: 
  ## Description

**transmission-qt** is a fast and easy BitTorrent client.

BitTorrent is a peer-to-peer file transfer protocol which uses a metainfo file (usually with the .torrent file extension) and a central tracker to distribute file data amongst a group of peers. For more information on the BitTorrent protocol see [http://www.bittorrent.org/](http://www.bittorrent.org/)

## Options

```
-h --help
```

: 
  Show help options
  
  **-g, --config-dir** *directory*  
  Where to look for configuration files. This can be used to swap between using the cli, daemon, gtk, and qt clients. See [http://trac.transmissionbt.com/wiki/ConfigFiles](http://trac.transmissionbt.com/wiki/ConfigFiles) for more information.
  
  **-m --minimized**  
  Start minimized in notification area
  
  **-p, --port** *port*  
  Port to use when connecting to an existing session
  
  **-r, --remote** *host*  
  Connect to an existing session at the specified hostname
  
  **-u, --username** *username*  
  Username to use when connecting to an existing session
  
  **-v, --version**  
  Show version number and exit
  
  **-w, --password** *password*  
  Password to use when connecting to an existing session
  
  Multiple .torrent files may be added at startup by appending them on the command line. If **transmission-qt** is already running, the torrents will be added to the running instance.
  
  ## Environment

```
TRANSMISSION_HOME
```

: 
  Sets the default config-dir.
  
  ## Files

```
~/.config/transmission
```

: 
  The config-dir used when neither [TRANSMISSION_HOME] nor [ **-g** ] is specified.
  
  ## Authors

**transmission-qt** was written by Charles Kerr, Josh Elsasser, Eric Petit, and Mitchell Livingston.

## See Also

**[transmission-create](https://linux.die.net/man/1/transmission-create)** (1), **[transmission-daemon](https://linux.die.net/man/1/transmission-daemon)** (1), **[transmission-edit](https://linux.die.net/man/1/transmission-edit)** (1), **[transmission-gtk](https://linux.die.net/man/1/transmission-gtk)** (1), **transmission-qt** (1), **[transmission-remote](https://linux.die.net/man/1/transmission-remote)** (1), **[transmission-show](https://linux.die.net/man/1/transmission-show)** (1)

[http://www.transmissionbt.com/](http://www.transmissionbt.com/)

BSD June 26, 2010 BSD

## Referenced By

**[transmission-cli](https://linux.die.net/man/1/transmission-cli)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX9ayaG7NBvG0hTKuKvBQ9ljcgzYwqJu1tUZcL0E-zYiq278TOCejWRTmxNxuqxe20gyGCVbYKkl5dQTLmzQdZoHTSGG60tRHzo-qIqR0DvcvZtpDKe5O9cn6AKUd4Aukb0edpQG-LnqQKEzy3ZLlmCieT_yi6bQy-eEVaWm2IiR_GZufgmcfda1Gwgd4KaNkWfHNdrWHrKEXvqumK71d68lzkFTWe78Tvk_VpFcw4ONhNFUqiW5c8wZwbpB3QuaMn1eU-5iApl6UsmQRjcIfAU4wwG2OrQeeghk7yhDztvnw_nyF4ZpOUsS73pDnExCfoc-9pG43t3WpzahP3ed40F-ZKBz4uCrR8IsDLVsa_1N2w5y_6CvDrd6DDl0_1f-RS85L4FUpNzlUh6LJKc5zvM9Ob26JmdV2y76Ck0LEHcKq3dnhTng3sHO976STQ_6dpnL8Nz2nJa6sVz23EHZV-7KUB2l6W-LnJQS2x199cPmGiIykZr2X7GuyyISEUG9G6cdr9RdOpXztbvZZDV52RV7UTisIBUGHdwUsPG3H2UrI--tgJtSOR9NtbN4jIlGqxOK61KpWkcY1FSn7X4KpdoW9ovnpWcgC88fl5PyH_-aGC8gN1ULW8Q-RXRIeLLIhUhYl7V2Ln5X7T99xXtSYml2MMg95lSRe3lSPIPUvZbiZmh7T6iUAhymgGRURVCAn1hV2_mqvs4tWD6RXS3hqQwm3TRuePVAJg5w_53aZotRDuRv7RrzcEAqMb8vVaERatldirtq6ykrpS1XJ2TNG5KM91Wq-2N7jh8-Jx1_lsh74Z4PV65M-eYJnxnw6eMhAkwdn6Vy5drEsyZL9IMqQs1f5dMY8ZqA6TVIONVg53fttgUJIm2fvPK691R3oq1dD8s02cLVS434GVa7GECOisPas69JctxGZVGAKPfRZzGshIERo3EV-YZl0bLE-ZfxFGm1FeecDRiYbCfG17ShDdidZlYG4seiI2ELWBAmAjxYgJDuw9nvjmxr59Whe7_j8gnJyAc1PF6IFtLy2jFV8MASnms2AzoP0S-qwnEO5gk_CePm7edG-kscLMCTmH44pCJLo8Nn5Igf2im9bVhww-2rwMMXEyY5g6urI3lM9yZsRlWX2ZU2ouRSo112FB7s0UGaiUrfqRPVt5akA50CWXB71q_6BdOEKoyw8LdReUN7BOlcqEoBobT2wY6ToFQJBd10-NKKYw1sOnL3mXtwnUdeBTq3OliLlE3CYcH5Ofd9z4djONBLffokSEWXc30JiM8IM0C9TdhOxis--RhEhvMLRE05QYLIRZpUhFg_xGNLgPgkzY7Y-dlTx7tPDIT-kRNsn2G05UlZFqin7v0SUyJqAyCQY-NXqJpTsG3sQ8S046DxFpBObKVm6xABMfoL7G6HpS2lgAcWgwagnRnL8gFjGMCPUELRTp1AKORKUzt3OEOY3xtOILQR2Dw4tADzr0hVOjwVpqMjl-QGbfVhPFOfThnTsRu2N-4SpTajVfTsUe6ydcYFoXCthSfK31_C31gmB_vm0BZvRd6x17Prwk20faWXznm2Oayq_LRQ2m3K4zpPP9U7XBl1uVhtoQ8I4KbRYfpqncHt9XmfyXeA_KRYSIu9xJwV_w8I6TNvHThh4bZRMpSVU43Az5cTjQ6hFVR4YKc22YAcZ263jkvmzjtGteQIHdluh7iLi_C2-nqmAasnYNMCfWIF6NJvniWTLe9s2GOVdO5A_6Ax2RnSqdV8tYTCdhCnjWMoIutwg0B8kqc39xnewayfKDDc_htKR6TEl12ECnv138tKQ8KiE9GGB7fzC53bEUlMLXfZFIjYiCzx989ltmhtTfLWbB3Twhqx4KpBH_Lejx5OXsgQr-CO8vA2QGon37pH8S7gwURxrs8KT11l8ZAbTh6Pw51sfqOjQus_yqtTmvGQEoVAb-9_7kqqRjAQBzoZZFAFtcvNnlJkmehL0KZzug93UtcFrRJ4sb7A3gDrQhNnloUvFIsL4pZ9F1_imCECdog-cBjsGa2Pjb4RzbWzeOI9EN34syYHESRc26epztoCHrtykc4wZqRH1MEiNb5UdKSoSSlQuM_NuCzPmdXM5ue6UZe8MdSKalB-XrD5pxKWBjM4UDdAyAl0etBz07AMS5GND6cN31S9wpt96m_cTckqSnd7d6jae098AVdFW-_eMx3GjS1molx8C-fcxT1RRFAEueV3FAukvTgVbWix9pQA_XT-dQsigWRECfhmfGktqcvZTosQOjayKmy53nwJceFglwbQNKa5omA0D2NO6aG3bop5a1Mm_qaNjhn6slPs4QjQ5haG_GSwHXpBQGH5DlFRuHeDJ6Yjq4uVWk9bndMj5SbswTpb8jDte9GjlmHunlygABnfBUO1D63FMHzKxYaNA9OW9b6rFdOCAcB3R6_iqDD3eGvGjCOPn51H8OjNzgKb98MQTHaub8IfiLzSicfo37nhUN5W83K2DG8R77B99lA_xR6pzhIGzXHtXc&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTYwcgk1HEQ-jtoUmePko7wpGEP_RGmrxyZhgBJbQnhHJjwByIx5BRaNUJx9v7cI7LDe5htSRZIPT_Mcdcy-1va1tKiIw)