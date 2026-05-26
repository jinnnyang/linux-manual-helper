---
title: "msiexec(1): Wine MSI Installer - Linux man page"
source: "https://linux.die.net/man/1/msiexec"
---

# msiexec(1) - Linux man page

## Name

msiexec - Wine MSI Installer

## Synopsis

**msiexec** *command* ***{required parameter} [optional parameter]*** ...

## Description

**msiexec** is the Wine MSI installer, which is command line compatible with its Microsoft Windows counterpart.

## Install Options

/i {package|productcode} [property=foobar]
: Install {package|productcode} with property=foobar.

/a {package|productcode} [property=foobar]
: Install {package|productcode} in administrator (network) mode.

/x {package|productcode} [property=foobar]
: Uninstall {package|productcode} with property=foobar.

/uninstall {package|productcode} [property=foobar]
: Same as /x.

## Repair Options

/f [p|o|e|d|c|a|u|m|s|v] {package|productcode}
: Repair an installation. Default options are 'omus'

p
: Reinstall the file if it is missing.

o
: Reinstall the file if it is missing or if any older version is installed.

e
: Reinstall the file if it is missing, or if the installed version is equal or older.

d
: Reinstall the file if it is missing or a different version is installed.

c
: Reinstall the file if it is missing or the checksum does not match.

a
: Reinstall all files.

u
: Rewrite all required user registry entries.

m
: Rewrite all required machine registry entries.

s
: Overwrite any conflicting shortcuts.

v
: Recache the local installation package from the source installation package.

## Patching

/p {patch} [property=foobar]
: Apply {patch}. This should not be used with any of the above options.

## UI Contol

/q{|n|b|r|f}
: These options allow changing the behavior of the UI when installing MSI packages.

/q
: Show no UI.

/qn
: Same as /q.

/qb
: Show a basic UI.

/qr
: Shows a reduced user UI.

/qf
: Shows a full UI.

## Logging

/l[*][i|w|e|a|r|u|c|m|o|p|v|][+|!] {logfile}
: Enable logging to {logfile}. Defaults are 'iwearmo'.

*
: Enable all logging options except 'v' and 'x'.

i
: Log status messages.

w
: Log nonfatal warnings.

e
: Log all error messages.

a
: Log start of actions.

r
: Log action specifc records.

u
: Log user requests.

c
: Log initial UI parameters.

m
: Log out of memory errors.

o
: Log out of diskspace messages.

p
: Log terminal properties.

v
: Verbose logging.

x
: Log extra debugging messages.

+
: Append logging to existing file.

!
: Flush each line to log.

## Other Options

/h
: Show help.

/j[u|m] {package|productcode} [/t transform] [/g languageid]
: Advertise {package} optionally with /t {transform} and /g {languageid}.

/y
: Register MSI service.

/z
: Unregister MSI service.

/?
: Same as /h.

## See Also

*****[wine](https://linux.die.net/man/1/wine)** (1)*** **,** [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWpwfb2v3yZOMsB7dOaHxLmLEE1XELyFg98EJaKV9lv3JRieLe0c-bAfbXlz36u4D2kLzDuyU2_-JQ6H_HgdsQuPOxFqNjaUmvP8L4sNDV4stMCZBvvZJNk-ICqpyk29YwSgSY_5MRH1yS3IGgBN7edlI45ojycv_uedi_FcNyYUL-ituN_ntgr7WD_cH4PBSyQ7tO-Uw2hd3ng8hf4l4nmfI3I4NeU410tdilFaE_17JBjADjtyz7fWn16nPgGiOW23HJEQo63iye7mY8P3981Ywvpz3xeRJxmEgKt4N7MJ1ujzYGe1yHWBXl6EYDqBFGcG_p5P-k07usk8GRcI7_ZwjFQhbCyLkDiPkY6CFAqf4jvaZRTiaKfEnCNuNMRO4jfE_FYc_YUsNjVaTGR9NGflqTkZ1H7E_r_3dd_pJ3Tb7hKbVBaLLiwVflKjOu05yqXlr_5fpcwDq5SYfZulvaMSlsi59XyeuJeK3bRxKu7tylX7K4ON9ztKQ-aLuaHTUBgqIFfws5VoTlIRW4W4i_4WGa4XoXC26MRRklU7HOh6qaEVP0Z0izTAvjbuwhbQYoaZKwJfdgUqSqOjNRYj8WHznukgim1q48F1MzccssOCb2LOjtbF7Pp3Tl6KS_qo5fbiPFkHEE4FYAM-aMLfAForGkb-OCnqx_FDiuWNEUUsOlaFDdqJ_fA-aKJjR1xarHO-gbT6fG2QCfjb2jmLPCqlZ5FMH0GSc3zDcfwSP6TiV_Iq5-5Ipug63UGMDUYFuV0tSPU1J8G2bf8jTj4voPv5tol75G5r9e0M45Lx0YK2d0p8t0OfGEXl6WfHy-7_O3W7Ry3hM3WJhbHCY5KTTpfxL5HH0QspGw30Vnwm459NxTcXfd77nSdmwSJ2QjFoOb9k21hiZaH5imwQQIQebGgPLF6ZlWPWliSRUSZK35JH2-paVpvao8ZdV8MmSkFo7-UT_J6enjjJmmY4INsSVPESfL_eLtLfC001B6egIQe_MwgrFwLM_sBC49gw_FCciyNr--vMhKJIH0GoqnXbDFOBr0Xv6AQSKaeh7LNqmAXm08Ydx8yvPf48Opm_AH1KSZ4lE1ckrdyRX4wLHD148sPL5cqUK08GkObv1F4x3toMs5MpnhSpXwwU4H86iDtekHZwhzB9OeoU6RSvLzF7o2c6gzovQq-4r1WnLZr4bdrQDBkPymWPN_zR-Ss-myy9eJxOllvkb-InPXcZoM2kFAe8U8AoNnPdWsYZdPUjNyKHlXMU8wCEDue7vICUkDf3FbwvbMMB1yMesw8AUC_aqhj6EEpdm1VI125mxs9ka4qV3mQUzODTXYIHlXitXAKj3hKEAsEQI8MoHkXpjnb2hxltF-TkaT3CMm7Rzor9Oy1riAg_DyAQCBQOLN8YIzMuKuXn-8yM468nNZSCHX7mgQjIPXqu0fatwCz4YaTE7W_DT6GoNWiwvyXhUaWrJGzUdI2hSAlHOnexxIj1qXTUWirR_V45jaYbgqccQGed_I36r3Mwbpe2kBibVLGf1PYsyFs1bv0M216xGp67e-EQqoeVG6xEVrpAQryYnLP5bQc43ZALnJoMUNpcLsiIZTu48CwVIAcDmRSVCQf9NdmXlhqCnkq44kQPDFhTynlgn9FoL1NAiXFSqfBDcjNtHXs13hvCVJ5hsUmr4UpTyCtevVIuSOnfnPkfrjBl3PuWe8QMSK3OZTOnJBX55XwuH9xgXv_wvrddpETmizIh0KC9V6oy5R5McM_kH8tJoLQsoeBfYr6IOyIzHTxA45mSa_clhxFha_7PgrZmCFl2kAtUotO4Oczn2jb7ybXZ24AH7s0dZcw0gxC8hv-80Szcu2k5LMZOt2h16UIyTEGvxAlOnIp9sWPrnOgdrG6n-MGia38SpZHzlxlUpccN0MLUr3xuveMnShiz6ei6WJ65L1Ihwbv5-SrRVypGcZ-ZiV-r7x7cmdw0A33SHKCiY8q6yQexqa6Hs25BcYFqiPHtKGEqb5pn9gZdjzUGDCp0xcaCzykjhdNunVolG0tU3XdNcZfI5TUrin4Ct9A3AjInmM1xOiAiIB80H9GQWYg5Mdk7Z5bhBiuPeXEPld-GY_K3FiD6_t5Q3G26i0PbFHeGIBvPuqCx9VSWXo9RJofo5uu86wWmgc0OrwAzr6tBQc1XKrCl4Ano-OontfSNHAEUgzPnE3ofsnG759A_1MecL6MGNyIF2BuVpJXNVK_5tACOtfp-aQkCnLe9QyxIB3VrL9UiJ6gxaIRxNBy1ARYG-OYAfYtkCa5qvzNVlbVheOAJuALyIOIPvCI8l8mUfg88dqugqDENOJgv01HJtdRXZLRKSasyy_8bg43wwyZojNqCXqryZA0rbQFZKcVqCWr4bAsn0QxsZ3XN-IjgAiZr0XwsQAp4w5tU_Izub12yMJcgid9jtg-N8wyUts7EOT9ANoPjt0kiEzvp8NhgB2AqJMreFfNxnqrEF3oVayUoSN6MkBmsBXL0c1Y&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTibUiVEKXzhtdA6lLzLgk-gs5lHFm14inHHXi7Y-CcKBowJ-8ehhRdcjKNx4rzXYu6y_qPKfePcoXmKZkklyBkElqBzw)