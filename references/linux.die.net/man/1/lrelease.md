---
title: lrelease(1) - Linux man page
source: "https://linux.die.net/man/1/lrelease"
---

# lrelease(1) - Linux man page

## Name

lrelease - generate Qt message files from Qt Linguist translation files

## Synopsis

**lrelease** [ *options* ] *project-file* **  
lrelease** [ *options* ] *ts-files* [ -qm *qm-file* ]

## Description

This page documents the **Qt Linguist Release** tool for the Qt GUI toolkit. **Lrelease** reads a qmake/tmake project file (.pro file) and converts the translation files (.ts files) specified in it into Qt message files (.qm files) used by the application to translate.

The .qm file format is a compact binary format that provides extremely fast lookups for translations and that is used by Qt.

## Options

*-help*

Display the usage and exit.
*-nocompress*
: Do not compress the .qm files.

*-verbose*
: Explain what is being done.

*-version*
: Display the version of **lrelease** and exit.

## Usage

Here is an example .pro file that can be given to **lrelease:**

: 
  ```
  HEADERS         = funnydialog.h \
                    wackywidget.h
  SOURCES         = funnydialog.cpp \
                    main.cpp \
                    wackywidget.cpp
  FORMS           = fancybox.ui
  TRANSLATIONS    = gnomovision_dk.ts \
                    gnomovision_fi.ts \
                    gnomovision_no.ts \
                    gnomovision_se.ts
  ```

When running **lrelease** on this project file, the Qt message files gnomovision_dk.qm, gnomovision_fi.qm, gnomovision_no.qm and gnomovision_se.qm will be generated from gnomovision_dk.ts, gnomovision_fi.ts, gnomovision_no.ts and gnomovision_se.ts, respectively.

**Lrelease** can also be invoked with a list of .ts files to convert:
: 
  ```
  lrelease gnomovision_*.ts
  ```

## See Also

**[lupdate](https://linux.die.net/man/1/lupdate)** (1) and **[http://doc.trolltech.com/i18n.html](http://doc.trolltech.com/i18n.html)**

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWX11MPzAgWjo0ulkCfydRu4m6YBIiXQY_9GI3ltR4o2KlnRGfLXUcJ-Z1tEZBrloFvWM6zHBe4B9nd1Uf2H2AIZsG23lb1cPraG5s0e9wapHFNpirEdX5ssrj4XhN2mXuh_IPaR4YquKmq8518CKZgDZTzj0fNlQoi28i8C2xK84_Skge0oCSG7_me8VHPhqTqol2-vTzez__Gx1WvxYUBxMH3TsZZ9OmZz-RTuj1Mr1GDWfra2PEucH860G1x11YvIYtUUgYZwq8y_a-PrWgsqAczkiA0hhsgO9velHi1x5LxLf_iC26A_eli7nmyjNVwylzFNoMg_gtS1ketk7hvldDYxu2qkeANbzKSXel8vtMazXactJU_PWXCmsvmo9wsZplGWxn6AL6XHVCSTJdJ1nPuE0OaY43VzdoSLa90SPnHtwEDrYgOhMJ180yBCcgCujU6TA7N9Z9FuNG1avraJwAdaOCOgkt9RRGjRzjg46Mne78TLhkJzr9zqGVL1wGuoZL8cwTygq_t0jSHLts1QtnglM9U3uTiWNERWKZ2dSD8Ov1OVAnEJOL1fuVuKKn87jqdCmh-HsUWepDatWdE_q-zm0QPYNJoAs-MLOzC_I29_VhV8EvehlNuJqonn1Va2fa8b_YvjqM9HhQc1qWgo6bXTvcVqaE0UmZPEqkJ-IPjxxpl4DLfMu4bbGkzxHslm_VSDJIbSnSPFqlKMGSnfWOzbnUH4__YNNMedIOY3RdhPlN0uxYQeHBgJuMP9Ezq8i-3v00n4gUcRnCBYmdoCxmXR5u_UaClyNerhA311KfNS8Unx81AGq-5-wKp-ZszsYlrsQVbrX7RsTKfA8LfqG87uGY67mcTDhfjt7UUn-ajz8AaIdBSoe6UHvww6CVpUnf30b33CFn6OIp9SYIMRdVj-pPvuW-oQ92IF4UJCBEoojK5gT3C3U2aXqY0ydAp1mbQGoHp7VlN29CXvMGkmbpM9eSM3CLAtUzPndU_y8a56GZ2jcjK_bnYXAXnH5yrElxX2FspToXkpkaw3uofHkQPATlOSY5UtVSIcaCKDbzeTsjqtwxMizmcs-9e_m_hOyzFajH-PFPv5OKOSS9ez9LjYliLba0QN3MrCE1hhK8CVQu5e63LXR3c25-4DdTIpFD1Lg2g0XYPNz5njuyxlLtJwAkbjLomYqaiKllbVtGcc90CI1pNW5OqUl3Ja-YiFssSPeDuG66YeE9sQ2wLTyismTufz63NHIsWKB34-f9YCJhXYmsFT3HexJhah_DlolNv8W1oh-lrHu2MEuR4FkJA-1_uByqD8FvAfaVGbAzor_V8UgRnFeYTsfO6l_ds_heTQvouYATjkcfjyibQ3b3a0JUkH10kxbIxYEFoNxYARHBM5kz4Yqlc7kzhFxjsaT_FFuVPtj9aJ2GTGgC-2DuyBjjdbxwaZQuG06_B-biiLXebvWjGtaF8SXVshbSIswsmneMQt860vqZfQ46uOTSOi1JqC3CHRJQoP8u0-pLiI7gSuM7m7khK8-vyfgVWYjA7nDDPoogoVHQCwLI2FwViJ8xEFYsWI3-ZpuF7ToyjJAXzsuGUgiDAcUrIhpsk08viisfuL59LlIitPMhX_1NCOdkPkIXIuccMCv8lAkNYwreFb2VMCgo5OrG6El98OmbMK1LQpY5I4gomUfDOZom_FexvKsMeVUC_lr-kXvpUoxQanTEE6tpnpsidbEYcy5P8x0PhBIhvabJeDXQnkH6HHx6IkRHpFbIG1o_R_2LlRrFX6SJ5HjuU-cWjBffJcP0y96RDkDH8v0ykZPhVIWm79GuxSFOrVbAMgs_doYbxQK5MuVaPBkbMweXnyoKQWF5EMmMQvZTLl9rV1oH1jcvK7ZRiVtRMscPrKrfklng9f4jT0G7PU749bWd69Hhz5s29IR5tnicc2Cykqpk2E7NUBRfJLiLDAIECm9AQkpuAJqWHhEaLmoP1GU0EdG7A161egTTJG3X9ITWleYuiuRqi9UTenIWOTC8cetAEQJe5-ok2Z7NNyJQQTmELQ_2XUBxfAspUALGEJeOUMqJGlwv93xvKA5YmC7U6HeKpwkZhH9SSsujFW3rXUBoNzT9iYXZF8YZlrzMBaOavgXrlaOH9WCU696iTDSBeT0tyZRhvlc1bcVLNtZVGust7kDlB2pb4P6LtazcPdS5uNAguu5sxsWYYHkds_9IO94LICcN3VXO6wwFIE4ULLGh0gDYZt8VzYrIz_sRM-cu6OzS-c_CS1QpyRWputq0HzezR-rkufD9WSNdLfmkfxxRk9vMTTi-xOVVurG2_GZivvHrfQ9-pBwCyMSQKqvd8a4OsbL_evpnTL1YsFsgyNDI6vQsORmx97vDaIzI63CC2q4O2UvDWNHf0q6wew_3qOve-a0YdLt4iRYsxy_vyFKoJXq-rHch9SC1d6nYZ4KVDTkgBPJ210fvm1a8o2YJ0w6ysciWBOKznfOT7HESBbB9MlSRj9xW1Gz6RFBKFZ9BI7RraAv3YOvJClE0XVAHjx6E&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSJrQU3Iv3TS1SkmHJQjiBjl9xkjPpgKXhAcaJ9X6tC5iIvc4N1KpFhUbJc4XdZWoGQlV1zUpgQIOHBtB16ClDIasm2TQ)