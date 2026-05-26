---
title: "zcat(1): compress/expand files - Linux man page"
source: "https://linux.die.net/man/1/zcat"
---

# zcat(1) - Linux man page

## Name

gzip, gunzip, zcat - compress or expand files

## Synopsis

**gzip** [ **-acdfhlLnNrtvV19** ] [ **-S suffix** ] [ *name ...* ] **  
gunzip** [ **-acfhlLnNrtvV** ] [ **-S suffix** ] [ *name ...* ] **  
zcat** [ **-fhLV** ] [ *name ...* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CJ1sC3mICatRMj7KB4A-i95qZBtKos4SHAaTx9ZfJFQoQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTVAU_Qwiz41ZOmpQWkBuNfPQiB6rZ68LGjxPwxH6JmbEe-Dhv9L1t7uX7TCweziqitJKEehfj6WeUtA0jt3heubElv4ssDjOnBwGyhgXlNMN50RLoYkijjtxH6sA5OoejztN4i-6A89rPPoSFPEnRmtmZ7yZnWwBMV6H0EjKFfozQ98n5ww9lMIEmEGxJ-j6KpO_HKdwFiEde2BYeUlKdybGyuE9UzURgb0MixXcVSVfaav-zjR5bFU7Et0bJiTEv6vFUeXRq1hCU26skd2fdS5d__CbWa-sAE_OTmltkFiAWEjs_WV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJma4MiuspQDsQlXKcyVnbTmiIAKAZgLAcgLAaIMSioKCgiO37ECleKxAmIZChdjb20uYW1vbWVkaWEubXVzY2xlbWF0ZWoZChdjb20uYW1vbWVkaWEubWFkbXVzY2xlc3gBiAEBkAEBqg0CSlDIDQHqDRMIoLjgyK6ylAMVD1kABh2iuyZj8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAEA58EASCjE4NjI3Nzk2NDIYAbIYCRICi08YAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI1LPgyK6ylAMVD1kABh2iuyZjEAEYASAAEgLVIvD_BwE&num=1&cid=CAQS0QEABaugfasssofIl91w9wY8S8bqd_MLedyoo3-HnPv-2z4dLNd8UjLlhADDqbuUG_lCGckeRP2QA8waf9XufsoSiReKiNfVnKDMfV0O6rWdBWFeyzI74IT5KdBb1VNlEJ4_apkNzUPoubY7yUxnCvtbhq0D_nPXij2oJ2W0iDvDmkKGXdJl0W39VSUKL4qEZ6oZKM4-6YkBB1FM03yN_Pf-NrDenPLDTezxK0YcA_OKKMMkPutM4RD1BA9R95UhOnUxlmyQhL-d9jr0CdAzO5VIFxgB&sig=AOD64_1eHTjSv8VIbTKsIptdfF_dXW7sgA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMI1LPgyK6ylAMVD1kABh2iuyZjEAEYASAAEgLVIvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUkRDepk5jWDIHZeCfsjQCnPT0yZZxzuJYpd4xpxDLgpFNI-6hG0-1yNQUBvjFhe68HZ7GPhWSFg2KJeInIH3GfdY8wJOF_sAz5z1H34Aki1XM_wUhK3O2SP-nq0XwoAlhgdq57F6VFE-D2VvmxgUuzCBqH7lVzdpoLh4dCU4rvmNQScSfjrZz4Mci75xtR4jd8NLX-j8Oh2I5-kL8dGKS2l-ksRF0X7Z2QCu0xg03tAgte42bFBTvq3C0hYRq_0Pz9Cm5xaxrWhKWxrshSL5L0F9APHwKd4LU4hs5YWYTBRTCjDKepyk-QjDwG1yTr1wWKNnj58LqCZLeXImVwOAABGnv5XM7vonGug2Rvz7YvZZhewHn_wIsLGDrnaZtszv2deQJd47Ma6Qw3_1cZtk6vPEhIXL3ZamUMbtyJYe-Pgg4Hhb256Hzj9Ml2mFttfY7P_E7lU8d0n6rmYG0Jm0ccefC3h5ehZh2N8_T5QePz_G7CQADQzjCMzKLmRU8HDL16-BnjU0eeNdW_nwG65H1cAhly8c5D9Xxd8rHdmGlOc-1lYQ94YeyJlauzpc-bGgeYSyy07HvSvx9d9ufBxXh5B7yPT0C87Fdakipy2TW_2CDnJ6NPZ61tfiNS14ZgES6RSm5eGUsqoj_VdWzSHW1GDZAiOvEYFK0GjEMajo57oqPzYKFZ1yzAKCpWyTPdTimBn67dXEzV34T21l56ImPyg9AxRHz39bnmf1vHe2RVV2LkjdPQDXsovLk5ahIj9gJccSd_gyw-tijHKnV4Ta3C1y_Zi1TuojOc1HZraOT2xh_ppyeC3B4s4RQ8LqBFvsGqfwMbM71EYCvZHS7lmbLOlSaJV4tYJe8-cppOgi4Z59aITJr9Zd57KOrdBopTnKrD0PZEXJgwWE9hW0OsZzPmSPwtEgsDjIIm_JJEARTdK9afW7v-myRDWIORB_55alv7EU30pQlVDyD9ILb3aT0N45kYv21IAXqYQE2Tr-wYGOh9coj2Nys0hRrQV9tfVkB24NIqiyU_WdF-mzoUfTEb9AiK_B3DxOcG_-PBd9I_KPfIFBWylBjoHxDiwzzbHpRp8r-M0kIcKuHoadI0iZK2yyM_eTX72YJLbzchWzBJRW7_P8O7nE7Y-5Q8s5A3ffiWsC_Y6IMCSegszHo-BvKLHrb8_CIcOJc1J46q4Zx-JmJBdRHFy9R1LBNy7XfkE-bfUiVXic7-F91Btg8Orv1NZ0MwCvYZHxhWOj08o6KfrILPk__GhOHnPvoa2zFgblNL1h_a7_4gs-OhXQwjnyTDz3Vomb1oVfbXpQ-6794iUZ0Kz565xr-GlKjog7E7neflUOyxggflgYlJl-CyeSBqXuvpbtQUXQpgVXYb_9_K2zBvjKPIKfVp3Mam_fxgKY0VVSafokImyWu8gq0dPCP0jESXXgUxa6wwARggK308OdQrcv2cfEEukqyz2pqTFpzyu86Gfdi96qcwYQTH25igHcM1TXOi3MvstDmdsVZ858Njtz6NGPjUXngoDPwXa6qd4YsCr2vNsGJqDd4qPddJbUZNScPesA5yML2gyFjGR2X_OPeRwZe8F5MZoM95tVtrqz-bW_j8IjAonvqvN5toHnJijpzXvqejp8njr-GMYScKPwOVTBpBxeiO1J6N-GMzsOQOyjL9sOQcaJ7Jnf-ULcT5dZya95Yc2Y5uP2_E2NO21F65W1iQTqOpdjY52_tKwnx1msW7TxKQ10uMRblo2jxdGrp1vngaAjlS3V-XN0DcyTGisWQ1VkMcsfJ6ChYv6gLk1u3gHLXxBjt6suWprWExdycz6SKSwT_-E1yFiXS7lzdwOnYxjacoR9zsSB1ilmySaeJk3su_petvgwov9BpV5wsIs8ZjpgZcg_aqTiT-0A-2Ow1QC-R2DXc0kw1Ys8YHs2iJ3T-epWRqAx_piTB1XOJaVB15Za1OMxGYip1UzvzFwUMtSeCRNYsDamfaxPcuWxdTipGGDFeJIr1W3PfXYweQAZNIU5aMlLOeE_DHq49vc6yaEhAmw5fT8J3eFBS9u7ZeZ8NqyDEaCJP37YpQU4pOUufMk8snZBsQ-vTO-d5eT8eKTZK9csozsCHq6fCvrCcUmNQddL68_kJggxPIcx5dhWgvGSM2XLQPFx1C9okFyq37F75zkjwPYQqXy1FPCkuWyMtwMnZLBSZ3xwKWP8L9yhY0YjWArzpfTniZnWMlCjuGwMM9aaFHF7s-U2IUWm4DZtZJlF67GSXjWpSYXWoRyoIjalsPbbOBnHcnc1eFXmRW3owXAHvOqSxRTFgF3Zv2fX6hxQfruHTYcy2xG7IBketegNEtsX64W7Cqt0SmVGyWmz2UX6v1reGfLAVP-rw-VdIjugInu3BGsTW9QwJIdghzBKEKZmhgoClw5kwHV1oi6npcfzd-u7gLzKPZ68DRZmKNtV-LUf3xT4TH77PV0T0_3o3dCpwOy2aopOorEJkbYuiLu4xk&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTDg0hIo2DHxca-mpoxl_pFG_SAho2kEexiLnDSXJyybATTeRTjyv5ixlbXNpDO_D0ZvYd-7GUItgB49FiakTQFjg-frg)

*Gzip* reduces the size of the named files using Lempel-Ziv coding (LZ77). Whenever possible, each file is replaced by one with the extension **.gz,** while keeping the same ownership modes, access and modification times. (The default extension is **-gz** for VMS, **z** for MSDOS, OS/2 FAT, Windows NT FAT and Atari.) If no files are specified, or if a file name is "-", the standard input is compressed to the standard output. *Gzip* will only attempt to compress regular files. In particular, it will ignore symbolic links.

If the compressed file name is too long for its file system, *gzip* truncates it. *Gzip* attempts to truncate only the parts of the file name longer than 3 characters. (A part is delimited by dots.) If the name consists of small parts only, the longest parts are truncated. For example, if file names are limited to 14 characters, gzip.msdos.exe is compressed to gzi.msd.exe.gz. Names are not truncated on systems which do not have a limit on file name length.

By default, *gzip* keeps the original file name and timestamp in the compressed file. These are used when decompressing the file with the **-N** option. This is useful when the compressed file name was truncated or when the time stamp was not preserved after a file transfer.

Compressed files can be restored to their original form using *gzip -d* or *gunzip* or *zcat.* If the original name saved in the compressed file is not suitable for its file system, a new name is constructed from the original one to make it legal.

*gunzip* takes a list of files on its command line and replaces each file whose name ends with .gz, -gz, .z, -z, _z or .Z and which begins with the correct magic number with an uncompressed file without the original extension. *gunzip* also recognizes the special extensions **.tgz** and **.taz** as shorthands for **.tar.gz** and **.tar.Z** respectively. When compressing, *gzip* uses the **.tgz** extension if necessary instead of truncating a file with a **.tar** extension.

*gunzip* can currently decompress files created by *gzip, zip, compress, compress -H* or *pack.* The detection of the input format is automatic. When using the first two formats, *gunzip* checks a 32 bit CRC. For *pack, gunzip* checks the uncompressed length. The standard *compress* format was not designed to allow consistency checks. However *gunzip* is sometimes able to detect a bad .Z file. If you get an error when uncompressing a .Z file, do not assume that the .Z file is correct simply because the standard *uncompress* does not complain. This generally means that the standard *uncompress* does not check its input, and happily generates garbage output. The SCO compress -H format (lzh compression method) does not include a CRC but also allows some consistency checks.

Files created by *zip* can be uncompressed by gzip only if they have a single member compressed with the 'deflation' method. This feature is only intended to help conversion of tar.zip files to the tar.gz format. To extract a *zip* file with a single member, use a command like *gunzip <foo.zip* or *gunzip -S .zip foo.zip* . To extract zip files with several members, use *unzip* instead of *gunzip.*

*zcat* is identical to *gunzip* **-c.** (On some systems, *zcat* may be installed as *gzcat* to preserve the original link to *compress.) zcat* uncompresses either a list of files on the command line or its standard input and writes the uncompressed data on standard output. *zcat* will uncompress files that have the correct magic number whether they have a **.gz** suffix or not.

*Gzip* uses the Lempel-Ziv algorithm used in *zip* and PKZIP. The amount of compression obtained depends on the size of the input and the distribution of common substrings. Typically, text such as source code or English is reduced by 60-70%. Compression is generally much better than that achieved by LZW (as used in *compress* ), Huffman coding (as used in *pack* ), or adaptive Huffman coding ( *compact* ).

Compression is always performed, even if the compressed file is slightly larger than the original. The worst case expansion is a few bytes for the gzip file header, plus 5 bytes every 32K block, or an expansion ratio of 0.015% for large files. Note that the actual number of used disk blocks almost never increases. *gzip* preserves the mode, ownership and timestamps of files when compressing or decompressing.

The *gzip* file format is specified in P. Deutsch, GZIP file format specification version 4.3, <[ftp://ftp.isi.edu/in-notes/rfc1952.txt](ftp://ftp.isi.edu/in-notes/rfc1952.txt)>, Internet RFC 1952 (May 1996). The *zip* deflation format is specified in P. Deutsch, DEFLATE Compressed Data Format Specification version 1.3, <[ftp://ftp.isi.edu/in-notes/rfc1951.txt](ftp://ftp.isi.edu/in-notes/rfc1951.txt)>, Internet RFC 1951 (May 1996).

## Options

**-a --ascii**

: Ascii text mode: convert end-of-lines using local conventions. This option is supported only on some non-Unix systems. For MSDOS, CR LF is converted to LF when compressing, and LF is converted to CR LF when decompressing.

**-c --stdout --to-stdout**
: Write output on standard output; keep original files unchanged. If there are several input files, the output consists of a sequence of independently compressed members. To obtain better compression, concatenate all input files before compressing them.

**-d --decompress --uncompress**
: Decompress.

**-f --force**
: Force compression or decompression even if the file has multiple links or the corresponding file already exists, or if the compressed data is read from or written to a terminal. If the input data is not in a format recognized by *gzip,* and if the option --stdout is also given, copy the input data without change to the standard output: let *zcat* behave as *cat.* If **-f** is not given, and when not running in the background, *gzip* prompts to verify whether an existing file should be overwritten.

**-h --help**
: Display a help screen and quit.

**-l --list**
: 
  For each compressed file, list the following fields:
  
  compressed size: size of the compressed file uncompressed size: size of the uncompressed file ratio: compression ratio (0.0% if unknown) uncompressed_name: name of the uncompressed file
  
  The uncompressed size is given as -1 for files not in gzip format, such as compressed .Z files. To get the uncompressed size for such a file, you can use:
  
  zcat file.Z | wc -c
  
  In combination with the --verbose option, the following fields are also displayed:
  
  method: compression method crc: the 32-bit CRC of the uncompressed data date & time: time stamp for the uncompressed file
  
  The compression methods currently supported are deflate, compress, lzh (SCO compress -H) and pack. The crc is given as ffffffff for a file not in gzip format.
  
  With --name, the uncompressed name, date and time are those stored within the compress file if present.
  
  With --verbose, the size totals and compression ratio for all files is also displayed, unless some sizes are unknown. With --quiet, the title and totals lines are not displayed.

**-L --license**
: Display the *gzip* license and quit.

**-n --no-name**
: When compressing, do not save the original file name and time stamp by default. (The original name is always saved if the name had to be truncated.) When decompressing, do not restore the original file name if present (remove only the *gzip* suffix from the compressed file name) and do not restore the original time stamp if present (copy it from the compressed file). This option is the default when decompressing.

**-N --name**
: When compressing, always save the original file name and time stamp; this is the default. When decompressing, restore the original file name and time stamp if present. This option is useful on systems which have a limit on file name length or when the time stamp has been lost after a file transfer.

**-q --quiet**
: Suppress all warnings.

**-r --recursive**
: Travel the directory structure recursively. If any of the file names specified on the command line are directories, *gzip* will descend into the directory and compress all the files it finds there (or decompress them in the case of *gunzip* ).

**-S .suf --suffix .suf**
: 
  When compressing, use suffix .suf instead of .gz. Any non-empty suffix can be given, but suffixes other than .z and .gz should be avoided to avoid confusion when files are transferred to other systems.
  
  When decompressing, add .suf to the beginning of the list of suffixes to try, when deriving an output file name from an input file name.
  
  **pack** (1) *.*

**-t --test**
: Test. Check the compressed file integrity.

**-v --verbose**
: Verbose. Display the name and percentage reduction for each file compressed or decompressed.

**-V --version**
: Version. Display the version number and compilation options then quit.

**-# --fast --best**
: Regulate the speed of compression using the specified digit *#* , where **-1** or **--fast** indicates the fastest compression method (less compression) and **-9** or **--best** indicates the slowest compression method (best compression). The default compression level is **-6** (that is, biased towards high compression at expense of speed).

## Advanced Usage

Multiple compressed files can be concatenated. In this case, *gunzip* will extract all members at once. For example:

gzip -c file1 > foo.gz gzip -c file2 >> foo.gz

Then

gunzip -c foo

is equivalent to

cat file1 file2

In case of damage to one member of a .gz file, other members can still be recovered (if the damaged member is removed). However, you can get better compression by compressing all members at once:

cat file1 file2 | gzip > foo.gz

compresses better than

gzip -c file1 file2 > foo.gz

If you want to recompress concatenated files to get better compression, do:

gzip -cd old.gz | gzip > new.gz

If a compressed file consists of several members, the uncompressed size and CRC reported by the --list option applies to the last member only. If you need the uncompressed size for all members, you can use:

gzip -cd file.gz | wc -c

If you wish to create a single archive file with multiple members so that members can later be extracted independently, use an archiver such as tar or zip. GNU tar supports the -z option to invoke gzip transparently. gzip is designed as a complement to tar, not as a replacement.

## Environment

The environment variable **GZIP** can hold a set of default options for *gzip.* These options are interpreted first and can be overwritten by explicit command line parameters. For example: for sh: GZIP="-8v --name"; export GZIP for csh: setenv GZIP "-8v --name" for MSDOS: set GZIP=-8v --name

On Vax/VMS, the name of the environment variable is GZIP_OPT, to avoid a conflict with the symbol set for invocation of the program.

## See Also

**[znew](https://linux.die.net/man/1/znew)** (1), **[zcmp](https://linux.die.net/man/1/zcmp)** (1), **[zmore](https://linux.die.net/man/1/zmore)** (1), **[zforce](https://linux.die.net/man/1/zforce)** (1), **[gzexe](https://linux.die.net/man/1/gzexe)** (1), **[zip](https://linux.die.net/man/1/zip)** (1), **[unzip](https://linux.die.net/man/1/unzip)** (1), **[compress](https://linux.die.net/man/1/compress)** (1), **pack** (1), **compact** (1)

The *gzip* file format is specified in P. Deutsch, GZIP file format specification version 4.3, **<[ftp://ftp.isi.edu/in-notes/rfc1952.txt](ftp://ftp.isi.edu/in-notes/rfc1952.txt)>** , Internet RFC 1952 (May 1996). The *zip* deflation format is specified in P. Deutsch, DEFLATE Compressed Data Format Specification version 1.3, **<[ftp://ftp.isi.edu/in-notes/rfc1951.txt](ftp://ftp.isi.edu/in-notes/rfc1951.txt)>** , Internet RFC 1951 (May 1996).

## Diagnostics

Exit status is normally 0; if an error occurs, exit status is 1. If a warning occurs, exit status is 2.

Usage: gzip [-cdfhlLnNrtvV19] [-S suffix] [file ...]
: Invalid options were specified on the command line.

*file* : not in gzip format
: The file specified to *gunzip* has not been compressed.

*file* : Corrupt input. Use zcat to recover some data.
: 
  The compressed file has been damaged. The data up to the point of failure can be recovered using
  
  zcat *file* > recover

*file* : compressed with *xx* bits, can only handle *yy* bits
: *File* was compressed (using LZW) by a program that could deal with more *bits* than the decompress code on this machine. Recompress the file with gzip, which compresses better and uses less memory.

*file* : already has .gz suffix -- no change
: The file is assumed to be already compressed. Rename the file and try again.

*file* already exists; do you wish to overwrite (y or n)?
: Respond "y" if you want the output file to be replaced; "n" if not.

gunzip: corrupt input
: A SIGSEGV violation was detected which usually means that the input file has been corrupted.

*xx.x%* Percentage of the input saved by compression.
: (Relevant only for **-v** and **-l** .)

-- not a regular file or directory: ignored
: When the input file is not a regular file or directory, (e.g. a symbolic link, socket, FIFO, device file), it is left unaltered.

-- has *xx* other links: unchanged
: The input file has links; it is left unchanged. See **[ln](https://linux.die.net/man/1/ln)** (1) for more information. Use the **-f** flag to force compression of multiply-linked files.

## Caveats

When writing compressed data to a tape, it is generally necessary to pad the output with zeroes up to a block boundary. When the data is read and the whole block is passed to *gunzip* for decompression, *gunzip* detects that there is extra trailing garbage after the compressed data and emits a warning by default. You have to use the --quiet option to suppress the warning. This option can be set in the **GZIP** environment variable as in: for sh: GZIP="-q" tar -xfz --block-compress /dev/rst0 for csh: (setenv GZIP -q; tar -xfz --block-compr /dev/rst0

In the above example, gzip is invoked implicitly by the -z option of GNU tar. Make sure that the same block size (-b option of tar) is used for reading and writing compressed data on tapes. (This example assumes you are using the GNU version of tar.)

## Bugs

The gzip format represents the input size modulo 2^32, so the --list option reports incorrect uncompressed sizes and compression ratios for uncompressed files 4 GB and larger. To work around this problem, you can use the following command to discover a large uncompressed file's true size:

zcat file.gz | wc -c

The --list option reports sizes as -1 and crc as ffffffff if the compressed file is on a non seekable media.

In some rare cases, the --best option gives worse compression than the default compression level (-6). On some highly redundant files, *compress* compresses better than *gzip.*

## Copyright Notice

Copyright © 1998, 1999, 2001, 2002 Free Software Foundation, Inc.  
Copyright © 1992, 1993 Jean-loup Gailly

Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

Permission is granted to copy and distribute modified versions of this manual under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.

Permission is granted to copy and distribute translations of this manual into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.

## Referenced By

**[dictd](https://linux.die.net/man/8/dictd)** (8), **[dictzip](https://linux.die.net/man/1/dictzip)** (1), **[funzip](https://linux.die.net/man/1/funzip)** (1), **[proc](https://linux.die.net/man/5/proc)** (5)