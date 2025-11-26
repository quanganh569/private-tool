#!/bin/bash

# find . \( -name "l4w_*" -o -name "cyberjutsu_*" -o -name "bo8_*" \) -print0 | xargs -0 zip archive.zip

# ./sync.sh <ssh host>

scp -r ./osmedeus-base/* root@$1:/root/osmedeus-base/
scp ./config.yaml root@$1:/root/.osmedeus/config.yaml
ssh root@$1 "chmod +x -R /root/osmedeus-base/binaries/"

echo "[+] update script done"