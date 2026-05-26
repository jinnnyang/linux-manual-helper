# Local Linux Man Pages Cache Directory

Place your crawled `linux.die.net` documentation directory here.

The final structure should look like:
`linux_manual_helper/references/linux.die.net/man/...`

Once the files are here, the `fetch.py` script will recursively scan this folder and retrieve the full manuals locally during Tier 2 queries.
