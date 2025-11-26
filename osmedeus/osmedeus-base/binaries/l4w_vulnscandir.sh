#!/bin/bash
# l4w_vulnscandir.sh {domain}
echo Scanning directory with wordlist+ext: $1 \(domain: $2\)
osmedeus scan -f l4w_vulnscandir -t $1 -w $2_vulnscandir --debug > ~/.osmedeus/workspaces/$2_runtime_vulnscandir