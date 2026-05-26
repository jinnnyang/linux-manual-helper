---
title: cannakill(1) - Linux man page
source: "https://linux.die.net/man/1/cannakill"
---

# cannakill(1) - Linux man page

## Name

cannakill - Terminate operation of the Kana-Kanji conversion server cannaserver

## Synopsis

**cannakill**

## Description

cannakill terminates operation of Kana-Kanji conversion server ***cannaserver** (1M)* . This causes the server to delete the socket and close all open dictionaries before terminating its processing.

The user who has started ***cannaserver** (1M)* or the super user can only use ***cannakill** (1M)* to terminate operation of canncannaer.

## Files

/var/run/.iroha_unix/IROHA[:num]
: Socket

## See Also

***cannaserver** (1M)* , ***[cannastat](https://linux.die.net/man/1/cannastat)** (1)* , ***[cannacheck](https://linux.die.net/man/1/cannacheck)** (1)*