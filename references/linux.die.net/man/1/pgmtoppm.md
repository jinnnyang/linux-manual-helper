---
title: "pgmtoppm(1): colorize PGM image into PPM image - Linux man page"
source: "https://linux.die.net/man/1/pgmtoppm"
---

# pgmtoppm(1) - Linux man page

## Name

pgmtoppm - colorize a PGM (grayscale) image into a PPM (color) image

## Synopsis

**pgmtoppm** *colorspec* [ *pgmfile* ] **pgmtoppm** *colorspec1* **-** *colorspec2* [ *pgmfile* ] **pgmtoppm -map=** *mapfile* [ *pgmfile* ]

Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.

## Description

This program is part of **Netpbm** (1).

**pgmtoppm** reads a PGM as input and produces a PPM file as output with a specific color assigned to each gray value in the input.

If you specify one color argument, black in the pgm file stays black and white in the pgm file turns into the specified color in the ppm file. Gray values in between are linearly mapped to differing intensities of the specified color.

If you specify two color arguments (separated by a hyphen), then black gets mapped to the first color and white gets mapped to the second and gray values in between get mapped linearly (across a three dimensional space) to colors in between.

Specify the color ( *color* ) as described for the argument of the **ppm_parsecolor()** library routine .

Also, you can specify an entire colormap with the **-map** option. The mapfile is just a **ppm** file; it can be any shape, all that matters is the colors in it and their order. In this case, black gets mapped into the first color in the map file, and white gets mapped to the last and gray values in between are mapped linearly onto the sequence of colors in between. The maxval of the output image is the maxval of the map image.

A more direct way to specify a particular color to replace each particular gray level is to use **pamlookup** . You make an index file that explicitly associates a color with each possible gray level.

## Note - Maxval

When you don't use **-map** , the 'maxval,' or depth, of the output image is the same as that of the input image. The maxval affects the color resolution, which may cause quantization errors you don't anticipate in your output. For example, you have a simple black and white image as a PGM with maxval 1. Run this image through **pgmtoppm 0f/00/00** to try to make the image black and faint red. Because the output image will also have maxval 1, there is no such thing as faint red. It has to be either full-on red or black. **pgmtoppm** rounds the color 0f/00/00 down to black, and you get an output image that is nothing but black.

The fix is easy: Pass the input through **pamdepth** on the way into **pgmtoppm** to increase its depth to something that would give you the resolution you need to get your desired color. In this case, **pamdepth 16** would do it. Or spare yourself the unnecessary thinking and just say **pamdepth 255** .

PBM input is a special case. While you might think this would be equivalent to a PGM with maxval 1 since only two gray levels are necessary to represent a PBM image, **pgmtoppm** , like all Netpbm programs, in fact treats it as a maxval of 255.

## See Also

**[pamdepth](https://linux.die.net/man/1/pamdepth)** (1), **[rgb3toppm](https://linux.die.net/man/1/rgb3toppm)** (1), **[ppmtopgm](https://linux.die.net/man/1/ppmtopgm)** (1), **[ppmtorgb3](https://linux.die.net/man/1/ppmtorgb3)** (1), **ppm** (1), **pgm** (1)

## Author

Copyright © 1991 by Jef Poskanzer.

## Referenced By

**[pamtopnm](https://linux.die.net/man/1/pamtopnm)** (1), **[ppmchange](https://linux.die.net/man/1/ppmchange)** (1), **[ppmcolormask](https://linux.die.net/man/1/ppmcolormask)** (1), **[ppmtoppm](https://linux.die.net/man/1/ppmtoppm)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUafFHKypD5lTkaAx2AEX2ThpmIRB6PMp4aEODXc_WRos5VDXJ8vFBSuYvy1l3Iw-YszxS0qj1xhItqK5B7cwqSd6BkoSqFhSJSeQhjQHzSeFfbapLHF4IaonWr7Zk5ab0EQrfEKyAb5qBZ7lBMjubALZhJv1qES09p9xDpot5oGJ_l7JLDxMBsbNctAhlSHQ92IDWtbjKUhMVJVNVT5It9q8SxYAbQamWddS3PKxKAJDT-X0_5PeG1MBDemrP4hC1bbikGDqmnR2S7nFXmZFHVvJABHBYdrfdyW5q8AViyg5eO_7PBvZ4xVZyXyjOg_232pvznhjMr8fu7BNR9KUBtqW8VVKAykCqGBFhjc8b1X6UNlkvTki5aLEmLfbOa_hdoywIfWYnPuhNs9j0ltvBRm_Z5HQQWiro-OgyjcYEOTZxCuRgRKTZv21IcWlhx8uMP_JqgDdP9hPGND0oVgBkVtFHZ6yv5h183fQFRdbamP-WRmVuc1aU01lk1veEWyQEUzEhAu7hdmVJvMHgSIiwomZq9ZDbrUu1BE5u0G5v-QOQOVjjxHeYbyDYZYAluktHmeMdbzQMiEAm7WzHDqR0MxzGDIDRPe8vFjwCy3M6G1hFUSudPcuSq4ekzCebGUmmtQHyCXHaLYFqDjR-E9rGFcN9RN8xmJZeq6rdgjIjoheYSIYkhtDV9zKBtDXR9LyIB9qeaTDFMB_Lf_pKIbjmB4Up5uM6Js8Osoz4tU5jemMtYxbGF2UQJY6MNATmyGhEFilkgcRfywnYj8EKrsQds_D2JYl7dUh3CEuDRZXzt3ubhJYeFfi4tBncPMDTYN9nysw5KNMBft5QoUvWc_iOuA1yANKBCWKaMgmBsaddzMNNhtyQfks1c7Mm-S1KR6ZX-YJ7AD_JCQUa_6IR26gbr81Gzf1zmS6dHNHg7lcf4iYO0q4FIFMt3b7CIGqBBQQEowAsmzKsIGj0HkPQu877OYyCt3Q7yL5ywAoZXCl4YFTl9IBRDNPBb0ALXnf-G41XkVN2LFsY-bGqS5sD6jrgJQfasrOpPwTmEjfBXU94G8X8Hu-VzuNB07oo0BX78W7vRApse18YtzzWYQFJxBXPnxDJx1igKhimAxeOwu1HnyaYxUv5zRQQ25q6GKsHcWsR5mbYx7vlpUa-BkeiHXOfbUTeSvQ7M4LjuvR6B8svzGeaDDpdu_tmE92boGdfjVrbq7g0zFJwm2Rt-wx9X4rstWKRvJYQk6eL2mkGy5yP-rzCE8JgHqZJ6POYitJdhqZTBI8knrEFC_lFiOKS8lFHcUz2JwlvUJUuTZ4g6d_1VSAmL27zkHMqZTkMHNov3mahTORXAXXJpHgxn_8q7iuoUxIqE3qt7SJB62Ic6HSslgDQE67jaCvcVJwWyZ8wpU5K5NAyji_W60cXC6BCBL3WwLEI135sFYjmmjz5iZG-VTQtNqWMExM0B9y8sWaz-X2dfCHpcAYUo7G9kU5oOhIUMakcBQeuP1QAfu79EygwPQsJP8J91wCQxq2sXa87xE_ARCCTyPlbHnuumXzk8ld_S8dxCGYjaYc5aTt-GnAM-XcU1LSL4bIZ8flykBmlQOF0vp7jHb6MYJJkiVuJUz1eQh64rDsiKdFVSdw_YvwxtX0pyA-wgDSBqE6G5AjqzG1QAfJDmmQgXtG3mzgScRPOMt0gfHaTxwTN8ssow2P8s9aaSzJkqXc2FSHL2-BUC10KllPYeXuBLwxVg9X9VQhQuWVDRWtRq1dje-ywKTI9glj6RU6q2mGdSep8vV0gF50lZIALqrhTteVYu4WRQKXd4CNMWupxeLPNZqlWGQBzXfTn_f2jQroTCP8ysuHbj2-7K6EEKuurvuqiy628gyp7g-vtMG7iqvZ3pmg5LnLchvSa1J83ZOHsM0IzudnwxV9N7ul_rEFJw2hW8m9jhUtN58H8krMlDSjkqchK69Z3t9Lb-kGCiQ3UMr-skToyZPNo9L0vaXB42VLcz5atmW5Vxx3TMlITr8ly6gFUDrj5YNzTe17yUm788DSbxKcoNhcdI1j2XDUYDmoYglqSj05ZUAvym20CqwBa_90oOv6JmzGswiaRr-8-6IpOeOeRpwf6f-y9xuPgBj8wXR36QXWgooQ7fkSbHiuvEdMqbxOJRIrhA90s0zzgGjXu-pv79H4IZcvoQPKBiRzwnoATVq4hU9ej8Wcl7Q5OVm5McPyvPeNL6CpmbYnrNAH_CQPcb4ZfRcNKnwm1VholXVW40OAFl_sQqwdUx-Bk7jAJSDqa009MAzPMNbu_El4aF0szfn1-X-eZzWeWMdEBxulfxpS8aWI1P2DOI35btLIX8vei9EWBNaukXXSMpViCFNvoKtxsuI-HkCtsrdiSAyrRuJljt1fEtTftQlwfaxtZy7z5v9R9Eh7KsEXNHWGowp5sTuZHe6BwEu-qr6FQud8beQOdquK0uXlBQQxwL6Zc_Y44lGJEiiHt1E_cChpHAgX2C5Y7W8XPv2BbRXYw9C-6vGNHsPyscOoZZgLcU89ebbgAJFwJB_tDVjw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTzJpe9iiiN2f1TaRYjS_Yr8y6n8CmjWvUeHp-88G1jTsKoXokeZu0zy2unW4aJAwMWjlLQlJ866gqPV5my4hmEwC9Ftw)