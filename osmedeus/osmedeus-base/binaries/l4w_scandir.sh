#!/bin/bash
# l4w_scandir_full.sh {domain}
echo Scanning directory with wordlist+ext: $2
osmedeus scan -f l4w_scandir_full -t $1 -w $2_scandir --debug > ~/.osmedeus/workspaces/$2_runtime_scandir