---
title: xr(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/xr"
---

# xr(1) - Linux man page

## Name

xr - Crossroads Load Balancer & Fail Over Utility

## Synopsis

**xr [--verbose] [--web-interface XRSERVER:PORT] --server tcp:XRSERVER:PORT --backend BACKEND:PORT [--backend BACKEND:PORT] ...**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDolBEIG4-oDV-i0J50IQAw&pixel=true) ![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRiOa5REgrsPj41FA_WPwQ9iUi_gk3vMwOVD6_bcL_gucIoBWuSMw4fAqrejDjMc5kBVE4YFOWKB2A7-c-JLQqUjUBnTQ) This manual page briefly documents XR, the Crossroads Load Balancer & Fail Over Utility.

XR is an open source load balancer and fail over utility for TCP based services. It is a dae mon running in user space, and features extensive configurability, polling of back ends using wake up calls, status reporting, many algorithms to select the 'right' back end for a reques t (and user-defined algorithms for very special cases), and much more.

XR is service-independent: it is usable for any TCP service, such as **HTTP** (S), SSH, SMTP, dat abase connections. In the case of HTTP balancing, XR handles multiple host balancing, and can provide session stickiness for back end processes that need sessions, but aren't session-awa re of other back ends.

XR furthermore features a management web interface and can be run as a stand-alone daemon, or via inetd.

Execute 'xr -h' to get a complete list of available command-line parameters.

## Example

xr --verbose --server tcp:0:80 --backend 10.1.1.1:80 --backend 10.1.1.2:80 --backend 10.1.1.

3:80 --web-interface 0:8001

This instructs XR to listen to port 80 and to dispatch traffic to the servers 10.1.1.1, 10.1.1.2 and 10.1.1.2, port 80. A web interface for the balancer is started on port 8001.

Direct your browser to the server running XR. You will see the pages served by one of the three back ends. The console where XR is started, will show what's going on (due to the presence of --verbose).

Direct your browser to the server running XR, but port 8001. You will see the web interface, which shows the status, and where you can alter some settings.

## See Also

***[xrctl](https://linux.die.net/man/1/xrctl)** (1)*

## Author

XR was written by Karel Kubat <[karel@kubat.nl](mailto:karel@kubat.nl)>. Web page: [http://crossroads.e-tunity.com](http://crossroads.e-tunity.com/)

This man page was written by Frederik Dannemare <[frederik@dannemare.net](mailto:frederik@dannemare.net)>.

## Referenced By

**[xrctl.xml](https://linux.die.net/man/5/xrctl.xml)** (5)