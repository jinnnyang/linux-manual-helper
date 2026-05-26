---
title: saquery(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/saquery"
---

# saquery(8) - Linux man page

## Name

saquery - query InfiniBand subnet administration attributes

## Synopsis

**saquery** [-h] [-d] [-p] [-N] [--list | -D] [-S] [-I] [-L] [-l] [-G] [-O] [-U] [-c] [-s] [-g] [-m] [-x] [-C ca_name] [-P ca_port] [--smkey val] [-t(imeout) <msec>] [--src-to-dst <src:dst>] [--sgid-to-dgid <sgid-dgid>] [--node-name-map <node-name-map>] [<name> | <lid> | <guid>]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGelFW6JasYKKU4zOm40vB4&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/b54aeb59af7942182896353c8c9cb587.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/b54aeb59af7942182896353c8c9cb587.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

saquery issues the selected SA query. Node records are queried by default.

## Options

**-p**
: get PathRecord info

**-N**
: get NodeRecord info

**--list | -D**
: get NodeDescriptions of CAs only

**-S**
: get ServiceRecord info

**-I**
: get InformInfoRecord (subscription) info

**-L**
: return the Lids of the name specified

**-l**
: return the unique Lid of the name specified

**-G**
: return the Guids of the name specified

**-O**
: return the name for the Lid specified

**-U**
: return the name for the Guid specified

**-c**
: get the SA's class port info

**-s**
: return the PortInfoRecords with isSM or isSMdisabled capability mask bit on

**-g**
: get multicast group info

**-m**
: get multicast member info. If a group is specified, limit the output to the group specified and print one line containing only the GUID and node description for each entry. Example: saquery -m 0xc000

**-x**
: get LinkRecord info

**--src-to-dst**
: get a PathRecord for <src:dst> where src and dst are either node names or LIDs

**--sgid-to-dgid**
: get a PathRecord for *sgid* to *dgid* where both GIDs are in an IPv6 format acceptable to ***[inet_pton](https://linux.die.net/man/3/inet_pton)** (3)* .

**-C** <ca_name>
: use the specified ca_name.

**-P** <ca_port>
: use the specified ca_port.

**--smkey** <val>
: use SM_Key value for the query. Will be used only with "trusted" queries. If non-numeric value (like 'x') is specified then saquery will prompt for a value.

**-t** , **-timeout** <msec>
: Specify SA query response timeout in milliseconds. Default is 100 milliseconds. You may want to use this option if IB_TIMEOUT is indicated.

**--node-name-map** <node-name-map>
: Specify a node name map. The node name map file maps GUIDs to more user friendly names. See *****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)*** for node name map file format. Only used with the **-O** and **-U** options.

Supported query names (and aliases):
: ClassPortInfo (CPI)  
  NodeRecord (NR) [lid]  
  PortInfoRecord (PIR) [[lid]/[port]/[options]]  
  SL2VLTableRecord (SL2VL) [[lid]/[in_port]/[out_port]]  
  PKeyTableRecord (PKTR) [[lid]/[port]/[block]]  
  VLArbitrationTableRecord (VLAR) [[lid]/[port]/[block]]  
  InformInfoRecord (IIR)  
  LinkRecord (LR) [[from_lid]/[from_port]] [[to_lid]/[to_port]]  
  ServiceRecord (SR)  
  PathRecord (PR)  
  MCMemberRecord (MCMR)  
  LFTRecord (LFTR) [[lid]/[block]]  
  MFTRecord (MFTR) [[mlid]/[position]/[block]]  
  GUIDInfoRecord (GIR) [[lid]/[block]]

**-d**
: enable debugging

**-h**
: show help

## Files

ib-node-name-map -- see ibnetdiscover

for more information

The node name map is used to specify user friendly names for nodes in the output. Node GUIDs are used to perform the lookup.

## Dependencies

OpenSM (or other running SM/SA), libosmcomp, libibumad, libibmad

## Authors

Ira Weiny
: < *[weiny2@llnl.gov](mailto:weiny2@llnl.gov)* >

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >