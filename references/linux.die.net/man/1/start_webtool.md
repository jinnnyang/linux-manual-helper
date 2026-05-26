---
title: "start_webtool(1): WebTool Start Script - Linux man pagetemu"
source: "https://linux.die.net/man/1/start_webtool"
---

# start_webtool(1) - Linux man page

## Name

start_webtool - WebTool Start Script

## Description

The *start_webtool* script starts WebTool, a WebTool application and a web browser pointing to this application.

## Exports

start_webtool application [ browser ]

> Starts WebTool, the given WebTool Application and a web browser pointing to this application.
> 
> If no argument is given, a list of available applications is displayed, e.g.
> 
> ```
> >start_webtool
> Starting webtool...
> WebTool is available at http://localhost:8888/
> Or  http://127.0.0.1:8888/
> Usage: start_webtool application [ browser ]
> Available applications are: [orber,appmon,crashdump_viewer,webcover]
> Default browser is 'iexplore' (Internet Explorer) on Windows or else 'firefox'
> ```
> 
> To start any of the listed applications, give the application name as the first argument, e.g.
> 
> ```
> >start_webtool webcover
> Starting webtool...
> WebTool is available at http://localhost:8888/
> Or  http://127.0.0.1:8888/
> Starting webcover...
> Sending URL to netscape...done
> ```
> 
> The WebTool application WebCover is then started and the default browser is used. The default browser is Internet Explorer on Windows or else Firefox.
> 
> To use another browser, give the browser's start command as the second argument, e.g.
> 
> ```
> >start_webtool webcover mozilla
> Starting webtool...
> WebTool is available at http://localhost:8888/
> Or  http://127.0.0.1:8888/
> Starting webcover...
> Sending URL to mozilla...done
> ```
> 
> If the given browser name is not known to WebTool, WebTool will run it as a command with the start URL as the only argument, e.g.
> 
> ```
> >start_webtool webcover mybrowser
> Starting webtool...
> WebTool is available at http://localhost:8888/
> Or  http://127.0.0.1:8888/
> Starting webcover...
> Starting mybrowser...
> ```
> 
> Here the command *"mybrowser http://localhost:8888/webcover"* is executed.

## See Also

*****[webtool](https://linux.die.net/man/3/webtool)** (3)***

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKokCrZd_rfoweW0tmGYlXE&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ-H3iC_zyBGr6F8V_bdEAv3knPceZAR9qUjaeE5hwSvj1Hpc9Eba8ZT3abox2zgdKww7VPYIXBLwWyZS4AeMAWoKv8bA)