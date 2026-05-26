---
title: "pvs(8): report info about physical volumes - Linux man pagetemutemu"
source: "https://linux.die.net/man/8/pvs"
---

# pvs(8) - Linux man page

## Name

pvs - report information about physical volumes

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELD81lTtpOPeFemHmw0pNSU&pixel=true) ![https://img.kwcdn.com/product/open/fced6d22cee340f98274c8167ae5a4ce-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/fced6d22cee340f98274c8167ae5a4ce-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQN-rY80DDitE1NQ0oetgrcrpCW7gAnwgjeRX0W8KYC3DBognoyEr6cvG_E2t0amX33aBdZtdN6SpK2KvPUS0t8wknPTg) **pvs** [ **-a** | **--all** ] [ **--aligned** ] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **--ignorelockingfailure** ] [ **--nameprefixes** ] [ **--noheadings** ] [ **--nosuffix** ] [ **-o** | **--options** [ *+* ] *Field* [ *,Field* ...]] [ **-O** | **--sort** [ *+* | *-* ] *Key1* [ *,* [ *+* | *-* ] *Key2* ...]] [ **-P** | **--partial** ] [ **--rows** ] [ **--segments** ] [ **--separator** *Separator* ] [ **--unbuffered** ] [ **--units** *hHbBsSkKmMgGtTpPeE* ] [ **--unquoted** ] [ **-v|--verbose** ] [ **--version]** [ *PhysicalVolume* [ *PhysicalVolume* ...]]

## Description

pvs produces formatted output about physical volumes.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**--all**
: Include information in the output about devices that have not been initialized with ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* .

**--aligned**
: Use with **--separator** to align the output columns.

**--nameprefixes**
: Add an "LVM2_" prefix plus the field name to the output. Useful with **--noheadings** to produce a list of field=value pairs that can be used to set environment variables (for example, in ***[udev](https://linux.die.net/man/7/udev)** (7)* rules).

**--noheadings**
: Suppress the headings line that is normally the first line of output. Useful if grepping the output.

**--nosuffix**
: Suppress the suffix on output sizes. Use with **--units** (except h and H) if processing the output.

**-o** , **--options**
: Comma-separated ordered list of columns. Precede the list with ' *+* ' to append to the default selection of columns.

Use **-o pv_all** to select all physical volume columns,
: and **-o pvseg_all** to select all Physical Volume segment columns.

Use **-o help** to view the full list of columns available.
Column names include: pv_fmt, pv_uuid, dev_size, pv_name, pv_mda_free,
: pv_mda_size, pe_start, pv_size, pv_free, pv_used, pv_attr, pv_pe_count, pv_pe_alloc_count, pv_tags, pv_mda_count, pv_mda_used_count, pvseg_start, and pvseg_size.

With **--segments** , any "pvseg_" prefixes are optional; otherwise any
: "pv_" prefixes are optional. Columns mentioned in ***[vgs](https://linux.die.net/man/8/vgs)** (8)* can also be chosen. The pv_attr bits are: (a)llocatable, **e** (x)ported and (m)issing.

**--segments**
: Produces one line of output for each contiguous allocation of space on each Physical Volume, showing the start (pvseg_start) and length (pvseg_size) in units of physical extents.

**-O** , **--sort**
: Comma-separated ordered list of columns to sort by. Replaces the default selection. Precede any column with ' *-* ' for a reverse sort on that column.

**--rows**
: Output columns as rows.

**--separator *Separator***
: String to use to separate each column. Useful if grepping the output.

**--unbuffered**
: Produce output immediately without sorting or aligning the columns properly.

**--units *hHbBsSkKmMgGtTpPeE***
: All sizes are output in these units: (h)uman-readable, (b)ytes, (s)ectors, (k)ilobytes, (m)egabytes, (g)igabytes, (t)erabytes, (p)etabytes, (e)xabytes. Capitalise to use multiples of 1000 (S.I.) instead of 1024. Can also specify custom units e.g. --units 3M

**--unquoted**
: When used with **--nameprefixes** , output values in the field=value pairs are not quoted.

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[pvdisplay](https://linux.die.net/man/8/pvdisplay)** (8)* , ***[lvs](https://linux.die.net/man/8/lvs)** (8)* , ***[vgs](https://linux.die.net/man/8/vgs)** (8)*

## Referenced By

**[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[lvdisplay](https://linux.die.net/man/8/lvdisplay)** (8), **[pvmove](https://linux.die.net/man/8/pvmove)** (8) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELD81lTtpOPeFemHmw0pNSU&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaREisyWn1uyBFVcntJan0aVzDmR-Oe5cuSdYudvAorZhfDH-9lw_nFnhI7IeCmw5yEiEclgnmcGMinB4CpoVwyqs7tNtw)