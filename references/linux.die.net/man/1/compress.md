---
title: "compress(1): compress/expand data - Linux man page"
source: "https://linux.die.net/man/1/compress"
---

# compress(1) - Linux man page

## Name

compress, uncompress, zcat - compress and expand data (version 4.1)

## Synopsis

**compress** [ **-f** ] [ **-v** ] [ **-c** ] [ **-V** ] [ **-r** ] [ **-b** *bits* ] [ *name ...* ] **  
uncompress** [ **-f** ] [ **-v** ] [ **-c** ] [ **-V** ] [ *name ...* ] **  
zcat** [ **-V** ] [ *name ...* ]

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUYsNc6fqLwMlu58tijkBLCscTOBx0jKdGI0pbsNVpoNAUffPpX5Ax_IEL-wjcF9ayf6ElgGSnEGc_b7WFYQngr7Xf8het5NiTirYeBSGASEkcl2GZYlNZ-oWd9GLp_H0bm34ZmhWFXZXNxgJ-KSZcfbbsXEDUjgQ3ZC4mewPQwILBr2PrENwMaUxH4iZ1CzcQ7Q_L9xCBWOmGr2fa68AbPqVJoAemKTs0Fs5UsW8IkO4bfnXdpzRqeYuMGCDNy_lQB4uPk4cdyOn7l2OzXemRa_qLJwg8UgWqOB1R2mWwbnLMZ0O2LlC7cKNd-nMPJ1oJ2wPA9u06r8mQ0LL5srv-JaZK8wLrHl-LuXUnzzMKEDsCtuPwQJE7hGxseUj_emzs1iZxWSi8SzCXBBxSU2svZGx_7u9R1w0Fy0Zj6szy4G14QJ34JxgQVKY-GLlbyo5rajIKyzC__BPWv4LobuTo329SAMmaVa0h8zpA4dn3D-Jqb-N5qAf3rIBeMKH24Lo8l1Jj0oIMDLgYGgk37sYs-6Sn4fy7MtYlCBk2SwUqDjTEE5kGMTEe4ZhXqpGf8lZzDo3WqEMvJgXc0dYvV5HVkEso7VNJUo3p8YWGSpbO5b0tk2ClEN9OzZqqosWfCynx2FrAGnTgbad8I0SaJVZ3WIi2rLNmDgaeU1zmNJkxm8WLc2o66KU-mvSyOeOOnEt6CLzmLMETAMs6AeQPSrbRQD-p38Tm7DGLWgzWC2AGRmGcRPrJRuuLzifQOrf1nYPKMo2qMpN9gq6A_40gqJoV6BaKr4wQij-Cx8poMpzMOiPV8_-1FQNE9C98e62zxMHeNEpWDU-whnouVuGkHV1aBmAt3FkxUhXlFY9Kbf0LAcfpUfgfOUWXo6zUJTHv6WpU187Zt2cYD-teyIDe7NUKv-NfxHo23QsI1Z8eLOLVmKjfQveoMuw34oG1QRgndFwJLJK5mTvynJ4SXyUY67_l5QvjXKHOqJMwTxLW_bsPSKjyTV993kdp0T1kxC4_xxBeD-elIhgf17IKnibwWyXnLllFfEAlFnEvO_-CE0zDDmnZfHB4iC6fGaD51RftcDkWDpDetVvR57BBgxVB0A50Ge926j9ttjh0cpF5FKGqJ9hVtQWFM6Ko64Z6p7O3w88eXZ6VLJmN0-ULqJ_Lfv5CM4zENZ_nWz1NtCp0dcwEDvrGYbLV6N8lmrgWD78UCnVPFwmgtKa93Cn3ozxx5qzW1FLA1Q1NWevqLhYakxwMbftWqcuAoqemagZaqpbgSBJxLgX46I5nrfDwfzd-VmRibcH16-ZhC8LsCuq-SgYxW6AaBnmppTrGOoM8nY4tEBJzRUQPyKMafzu4-5nO-zoUO53QHv5TYVR9Govmsb90yvUwlMETMA0Gwdds9bA85wGutuNp2loDNm1jOwl7QD8gGIz9Dq334ll44AaNyQiHEKWpVyh_hcghEJznzuij7XKCmJ_6McBxe0_DK2lifWP_Mil88IyuhxJfbxQ40IR2axV_eBcKYKOJn-Ngy5mwp7nPzN2EYbP5JIjW7fcMY25hH-JTmDlGhFaVXnFCd5Ib7CpTB2go60R6dME6bl56xb-tMo28fQmtkFWwAd-9CK-3FbRC4AMW2fK6fpInDd7BMXYU5esGeKbp-V2QnC2E1yK2pEI46odXH-lg1Auh0HDA1ojHlGWGVfuANvEHxonN4yC_HZjFIMsAR9H38US_gZQsipOTzJ2HzUHv9yQrnz1t4EIV4nl4e0ncWtbIQ5VCV00iQWfCLRtb4EXxXIrWcUwEk5HNoOJiXl834R9BmlSpjzvRZtH0Z15W6E5qCewShBI4cIFo7A_XJEYdn4MsJvxr5D7hQKlnOz2UTq5x5i0PITXRENFjdet29ZzFKz6kIOd3TxhvF_JaPWBx1ELG5pvB88RWfzGtM3orZHOocLFjtgVYQg5ISc4RBf3X6XF4BafHMxszFiFN9RW8MiMdDCwlJt3wQQbCXiVBw3JNDZE69WchDgFYAWsZYi8MR-HQSEV6tzT0pUr_IJ0GUvS8Hpd-HaHRXK1Uvyi2z2p1QCVZL3SgmUkZkGaIb-3Im64pakauD6OTtoGrnKuIuUzcfGFCyvhhwY2IMKnau-Q1PdTjeCE2NbE0rNWOCd9KXzDcviIk-4P2tZn0n3W5qbQM9auCSupD7a7XapPnXEYZBwdg0OluS2qMOz0bmqHDyJ9Pm-_NOXJIAOqLJV8Ayh23YSu7wERXJSyM3liYTssE8jFqBWbD-mLTSpGQ9NnKnwfU5XEueArsuAonBXD6i_vMvX9y7ioM5ozTUc1uXGwoxK3eIisGv3SfyLT9KJjks2tB1tNUPRPw2cP8P_lqRAFmYfiHXFwIgDTmiSbeqR3L0PS_gjuVe8X18ywvwHjQncri3WJyR8igIUVPwwFQ3jIKfYZPMIKGa7YURNCwOw7foDMa7D3WxR2Le-TF0NtDI-EoT1cYzgeo&opi=122715837)Learn moreReplayLearn more

*Compress* reduces the size of the named files using adaptive Lempel-Ziv coding. Whenever possible, each file is replaced by one with the extension **.Z,** while keeping the same ownership modes, access and modification times. If no files are specified, the standard input is compressed to the standard output. *Compress* will only attempt to compress regular files. In particular, it will ignore symbolic links. If a file has multiple hard links, *compress* will refuse to compress it unless the **-f** flag is given.

If **-f** is not given and *compress* is run in the foreground, the user is prompted as to whether an existing file should be overwritten.

Compressed files can be restored to their original form using *uncompress* or *zcat.*

*uncompress* takes a list of files on its command line and replaces each file whose name ends with **.Z** and which begins with the correct magic number with an uncompressed file without the **.Z.** The uncompressed file will have the mode, ownership and timestamps of the compressed file.

The **-c** option makes *compress/uncompress* write to the standard output; no files are changed.

*zcat* is identical to *uncompress* **-c.** *zcat* uncompresses either a list of files on the command line or its standard input and writes the uncompressed data on standard output. *zcat* will uncompress files that have the correct magic number whether they have a **.Z** suffix or not.

If the **-r** flag is specified, *compress* will operate recursively. If any of the file names specified on the command line are directories, *compress* will descend into the directory and compress all the files it finds there.

The **-V** flag tells each of these programs to print its version and patchlevel, along with any preprocessor flags specified during compilation, on stderr before doing any compression or uncompression.

*Compress* uses the modified Lempel-Ziv algorithm popularized in "A Technique for High Performance Data Compression", Terry A. Welch, *IEEE Computer,* vol. 17, no. 6 (June 1984), pp. 8-19. Common substrings in the file are first replaced by 9-bit codes 257 and up. When code 512 is reached, the algorithm switches to 10-bit codes and continues to use more bits until the limit specified by the **-b** flag is reached (default 16). *Bits* must be between 9 and 16. The default can be changed in the source to allow *compress* to be run on a smaller machine.

After the *bits* limit is attained, *compress* periodically checks the compression ratio. If it is increasing, *compress* continues to use the existing code dictionary. However, if the compression ratio decreases, *compress* discards the table of substrings and rebuilds it from scratch. This allows the algorithm to adapt to the next "block" of the file.

Note that the **-b** flag is omitted for *uncompress,* since the *bits* parameter specified during compression is encoded within the output, along with a magic number to ensure that neither decompression of random data nor recompression of compressed data is attempted.

The amount of compression obtained depends on the size of the input, the number of *bits* per code, and the distribution of common substrings. Typically, text such as source code or English is reduced by 50-60%. Compression is generally much better than that achieved by Huffman coding (as used in *pack* ), or adaptive Huffman coding ( *compact* ), and takes less time to compute.

Under the **-v** option, a message is printed yielding the percentage of reduction for each file compressed.

Exit status is normally 0; if the last file is larger after (attempted) compression, the status is 2; if an error occurs, exit status is 1.

## See Also

**pack** (1), **compact** (1)

## Diagnostics

Usage: compress [-dfvcVr] [-b maxbits] [file ...]

: Invalid options were specified on the command line.

Missing maxbits
: Maxbits must follow **-b** .

*file* : not in compressed format
: The file specified to *uncompress* has not been compressed.

*file* : compressed with *xx* bits, can only handle *yy* bits
: *File* was compressed by a program that could deal with more *bits* than the compress code on this machine. Recompress the file with smaller *bits* .

*file* : already has .Z suffix -- no change
: The file is assumed to be already compressed. Rename the file and try again.

*file* : filename too long to tack on .Z
: The file cannot be compressed because its name is longer than 12 characters. Rename and try again. This message does not occur on BSD systems.

*file* already exists; do you wish to overwrite (y or n)?
: Respond "y" if you want the output file to be replaced; "n" if not.

uncompress: corrupt input
: A SIGSEGV violation was detected which usually means that the input file has been corrupted.

Compression: *xx.xx%*
: Percentage of the input saved by compression. (Relevant only for **-v** .)

-- not a regular file or directory: ignored
: When the input file is not a regular file or directory, (e.g. a symbolic link, socket, FIFO, device file), it is left unaltered.

-- has *xx* other links: unchanged
: The input file has links; it is left unchanged. See **[ln](https://linux.die.net/man/1/ln)** (1) for more information. Use the **-f** flag to force compression of multiply-linked files.

-- file unchanged
: No savings is achieved by compression. The input remains virgin.

## Bugs

Although compressed files are compatible between machines with large memory, **-b** 12 should be used for file transfer to architectures with a small process data space (64KB or less, as exhibited by the DEC PDP series, the Intel 80286, etc.)

Invoking compress with a -r flag will occasionally cause it to produce spurious error warnings of the form

"<filename>.Z already has .Z suffix - ignored"
These warnings can be ignored. See the comments in compress.c:compdir() for an explanation.

## Referenced By

**[afio](https://linux.die.net/man/1/afio)** (1), **[amplot](https://linux.die.net/man/8/amplot)** (8), **[archivemount](https://linux.die.net/man/1/archivemount)** (1), **[bzz](https://linux.die.net/man/1/bzz)** (1), **[cboard](https://linux.die.net/man/6/cboard)** (6), **[fcat](https://linux.die.net/man/1/fcat)** (1), **[funzip](https://linux.die.net/man/1/funzip)** (1), **[gliv](https://linux.die.net/man/1/gliv)** (1), **[gzip](https://linux.die.net/man/1/gzip)** (1), **[libarchive](https://linux.die.net/man/3/libarchive)** (3), **[mailx](https://linux.die.net/man/1/mailx)** (1), **[man.config](https://linux.die.net/man/5/man.config)** (5), **[miff](https://linux.die.net/man/4/miff)** (4), **[mkcover](https://linux.die.net/man/8/mkcover)** (8), **[rnews](https://linux.die.net/man/1/rnews)** (1), **[shorten](https://linux.die.net/man/1/shorten)** (1), **[uuencode](https://linux.die.net/man/1/uuencode)** (1), **[zip](https://linux.die.net/man/1/zip)** (1), **[znew](https://linux.die.net/man/1/znew)** (1), **[zoo](https://linux.die.net/man/1/zoo)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUIbYCbF3iNnsWENhNnROFBWIDUW5GED291XUbMXQpMAuJf8y4r8_5ukU_qm1fQJNMcbAwK6JolY9ovrz2VBwAL9luJhegrrVnM-eEsjFq8GpHdI5qXj4VWJ8QEcjhNObj02-oAV1UQUktAUA_iUHCi2IuC0MnhB560AtC7gxZl0F3Yttcq6C2JUsmqgJtfm8xq8SbGaKO04-4b98Es4m1r2Hh7Wgbz9THWbsWjQjAz1k3ZrUYNcV8N75x5ExGCY4bE7t6VVvZ51vH2MGd63bLs3NgznEfDamSAZMZudtdwaRn7sSPkJdIL9QBZLJEpS_lCqLAf3oOvr4l-ujZn05tHRZq2POTCmdHI-KNdmmJ3d4XgpdmbYX_V80-j5bkfGp3ssecZR63WdRnaUmtUnJf95KQu0_LpaJWxZfE4-pNuzNrhqfLCtVhn3d59ZY4sN2or7nd4IZDkKpflTJ_Ydl48w5qPmIZLpOr2nJGkUjP3QmsABpmFy2shPvbxUW7-DmaprHayhCjQAdsOHY_ohLF9xxMc2UiH51e_1Y5foROgz3OWj7sKSsgT6_ikLzOjcbiAG3fsHs6C3AdfuuhAN60kjONliplz-_H6LyqwG7cgWfNmtAgDLhkItg1TEky8R53vjSEnZRsyWXCvpEGJyILTkKhMHnztnrno74D_nNBL9P-SbozFLGWHd5M78n9Jv59IX5zUsdARoLMvjdANwXnV4fdPo72cJvhnF2s4a4nFcKcAuFHo1sSSPivrr8I85TF-elHsnGteOS4DRVVPFabSmL2v8LTuG4G2hkaL7Y_yRTGbAVcE_q5Z1XH4PNcaLdod2c10Wp4Q5RDVBbH2T1CSb8ZkuZdC_0s6ynmf4sA-aJZGTLN9IJuvAc7TMt6ZQAhqf0XEi-e1581toUzJaoLdQMyr3OlAHOKsp19waEUqYFSy0CxCrUto-5ZG4bvR_lsm-53EwwdFi95TYNEwp9wgP2GI_6oyrS4u3eTdg1w-rJI7_R4liH4SMg93RHmW8O7Vc9uWUgPEeSEYYFKjaVeiskzTPOK-0gVcMCMlFpufDXQ9OysH5dboTmWAYoYCjFOuZweOjZBXH_ntBiQec6yg-A9LVOfvfdK0gj1RCD5a-44p8kWHFALAkiLv-pkM7fRiRhuCxPBRP6b678ya_zvbr28DuCLGsZAWL7fvwoe0GRRGxQ0S7n3No7lyfkR11Wapm0_7Ycr8g3WjCERJeLWiY2QVZppC-qbNxPyxi_8K24x20_KUMQHzTKRwh_R5S_DY3Bz1yMuNaxUgH4bHVi3k3QWEnbAdrmzxHF5lavb1891kbVlmpyBEhYPrnCRbEM6g9ZJezfkSi0drNAwI_oHmP5c17Ta_uq57bJwimz-jUcRnucZo00QRBA52UvgELCmC2o9r8IpDvSHwMut5PkgKkOmeC3ClV58RwrzQZzN617L6_cPWSRvHWa_EhYcvd1pskWZJmAsSSxlL1Kri1vMP60gqbTTM9GWF4yK8FU68jglaWxh3BVkHvoQMp1EwrWVFnCfNOD-oaSRIWRZDYma51sDFF52pzMgDvDJeoNqdREEnsnxSXffc_zMyq3EzkjQpramSYdfEM79jsNT-AWAJu6H2AnEvN4DcFVvhv5ZpEJGeR0pstXsDd9kio1wFUkyxNtjA4zkcNASXvTmt8UJg7s3m3mb8C4jmvsN5YbaGADcaVAPWPsERVJNDlZSsTodfQIM8fWTTjUD3qebakKqhI3O1TGylSpmRDmqcFs7klR9eiEaVhSq84zCsvANuf5h6BDqTdGV9XstuCl2S9a19JpBEn5BaXlkzs-fvwR0QJgvszMCPLvQJfdqsspJJ7sbvMIxE38p7ymBCtWP2fM-LLTIbdrNW8RU8rB4rSrVyHv4DWmTSFotLPT2VfoAJWyKzqDD0USVcxCvIUznFUYKSRzE5J_RLEmRNFuvPhdXtSXXuHjiy4OflA7JYkxUe7voUMQzKspmM98lvFq1s3FXKxMZgPNSj84SoVi5aGDMUHqpLo3c-CYBTF1r4d9y4ty14ltSSVvsY4dKZXNlyFUuOmBbx8svzp5-BkMSXqotgqO0BZbwJy4RyfIItofdUjKnc1zzuGR8hd1fcTV0S85nN4DQiaBoRz_1bv71wHGdtF-etkzYts-dbZph-Pi_PBUcFVUuwJ-a2I5mfXzfqdUJ5oq_DG_XeSficYiJmOB_O1FxGHB5tVEfGpbpp23_MXsO04ELDTLwko3ylneh00wmdbFx80bu5Gau2tfnA0aJOAj2phuLWnmD2Y_sBbObzfGt29t8REYKjWZH-IfvrR6wYwe4yLaprtzPF0Jz7JxQK4JjySmhkiHwb5MrRSNlYDWiyVsA6Sion4a5WORq2TwOQurERmGoSRXOwWF6n9itmaKBi0Wlo1vpDa9HyDbfT6-UAZnRyUNYjN-HBY7ZQq8tpKo6tgaP745JFyCMvrHxPzafH&opi=122715837)Learn moreReplayLearn more