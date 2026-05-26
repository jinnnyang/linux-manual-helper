---
title: wxcalendarevent(3) - Linux man page
source: "https://linux.die.net/man/3/wxcalendarevent"
---

# wxcalendarevent(3) - Linux man page

## Name

wxCalendarEvent - See external documentation: wxCalendarEvent.

## Description

See external documentation: wxCalendarEvent.

> Use **wxEvtHandler:connect/3** with EventType::
> : *calendar_sel_changed* , *calendar_day_changed* , *calendar_month_changed* , *calendar_year_changed* , *calendar_doubleclicked* ,
> 
> *calendar_weekday_clicked*

See also the message variant **#wxCalendar{** } event record type.

This class is derived (and can use functions) from:  
**wxDateEvent**  
**wxCommandEvent**  
**wxEvent**

## Data Types

> *wxCalendarEvent()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

getWeekDay(This::wxCalendarEvent()) -> WeekDay

> Types:
> : 
>   WeekDay = integer()

> See external documentation.  
> WeekDay is one of ?wxDateTime_Sun | ?wxDateTime_Mon | ?wxDateTime_Tue | ?wxDateTime_Wed | ?wxDateTime_Thu | ?wxDateTime_Fri | ?wxDateTime_Sat | ?wxDateTime_Inv_WeekDay

## Authors

<>