---
title: "dmtxquery(1): extract info from dmtxread output - Linux man page"
source: "https://linux.die.net/man/1/dmtxquery"
---

# dmtxquery(1) - Linux man page

## Name

dmtxquery - extract information from dmtxread output

## Synopsis

**dmtxquery** *PROPERTY* [ *OPTION* ]... [ *FILE* ]...

## Description

dmtxquery extracts information from the XML output from dmtxread for individual or grouped barcode scan results.

## Property

barcode.count count of all barcodes found in image

barcode. **N** . **BPROP** print BPROP property of Nth barcode

message.count count of all messages found in image

message. **N** . **MPROP** print MPROP property of Nth message

message. **N** .barcode.count count of all barcodes in Nth message

message. **N** .barcode. **M** Mth barcode of Nth message, print all

message. **N** .barcode. **M** . **BPROP** Mth barcode of Nth message, print BPROP

**BPROP** barcode properties: message message_number message_position  
matrix_size data_codewords error_codewords  
rotation data_regions_count interleaved_blocks

**MPROP** message properties: message data_codeword error_codeword

## Options

**-V** , **--version**
: Print program version information.

**--help**
: Display this help message and quit.

## Standards

ISO/IEC 16022:2000

ANSI/AIM BC11 ISS

## Bugs

Email bug reports to *[mike@dragonflylogic.com](mailto:mike@dragonflylogic.com)*

## Author

Copyright © 2008, 2009 Mike Laughton

## Referenced By

**[libdmtx](https://linux.die.net/man/3/libdmtx)** (3)