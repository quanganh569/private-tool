#!/bin/bash
# l4w_scandir_full.sh {url_file} {domain}
echo Scanning directory with wordlist+ext on target: $2;
echo Target list: $1;

osmedeus scan -f l4w_scandir_full -t $1 -w $2_scandir --debug > ~/workspaces-osmedeus/$2_runtime_scandir_full