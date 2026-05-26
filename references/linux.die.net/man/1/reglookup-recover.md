---
title: reglookup-recover(1) - Linux man page
source: "https://linux.die.net/man/1/reglookup-recover"
---

# reglookup-recover(1) - Linux man page

## Name

reglookup-recover - Windows NT+ registry deleted data recovery tool

## Synopsis

**reglookup-recover [options] *registry-file***

## Description

reglookup-recover attempts to scour a Windows registry hive for deleted data structures and outputs those found in a CSV-like format.

## Options

**reglookup-recover** accepts the following parameters:

T< **-v** T>
: Verbose output.

T< **-h** T>
: Enables the printing of a column header row. (default)

T< **-H** T>
: Disables the printing of a column header row.

T< **-l** T>
: Display cells which could not be interpreted as valid registry structures at the end of the output.

T< **-L** T>
: Do not display cells which could not be interpreted as valid registry structures. This is the default behavior.

T< **-r** T>
: Display raw cell contents for cells which were interpreted as intact data structures. This additional output will appear on the same line as the interpreted data.

T< **-R** T>
: Do not display raw cell contents for cells which were interpreted as intact data structures. This is the default behavior.

*registry-file*
: Required argument. Specifies the location of the registry file to read. The system registry files should be found under: **%SystemRoot%/system32/config** .

## Output

**reglookup-recover** generates a comma-separated values (CSV) like output and writes it to stdout. For more information on the syntax of the general format, see *****[reglookup](https://linux.die.net/man/1/reglookup)** (1)*** .

This tool is new and the output format, particularly the included columns, may change in future revisions. When this format stablizes, additional documentation will be included here.

## Examples

To dump the recoverable contents of a system registry hive:

```
T<
    reglookup-recover /mnt/win/c/WINDOWS/system32/config/system
      T>
```

Extract all available unallocated data, including unparsable unallocated space and the raw data associated with parsed cells in a user-specific registry:

```
T<
    reglookup-recover -r -l '/mnt/win/c/Documents and Settings/user/NTUSER.DAT'
      T>
```

## Bugs

This program has been smoke-tested against most current Windows target platforms, but a comprehensive test suite has not yet been developed. (Please report results to the development mailing list if you encounter any bugs. Sample registry files and/or patches are greatly appreciated.)

This program is new as of RegLookup release 0.9.0 and should be considered unstable.

For more information on registry format details and the recovery algorithm, see: [http://sentinelchicken.com/research/registry_format/](http://sentinelchicken.com/research/registry_format/) [http://sentinelchicken.com/research/registry_recovery/](http://sentinelchicken.com/research/registry_recovery/)

## Credits

This program was written by Timothy D. Morgan.

## License

Please see the file "LICENSE" included with this software distribution.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License version 3 for more details.

## See Also

***[reglookup-timeline](https://linux.die.net/man/1/reglookup-timeline)** (1) **reglookup-recover** (1)*