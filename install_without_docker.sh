#!/bin/bash

# Check if the script is running as root
if [ "$EUID" -ne 0 ]
  then echo "Please run as root"
  exit
fi

# Set environment variables
export DEBIAN_FRONTEND=noninteractive
export LANG="en_US.UTF-8"
export LANGUAGE="en_US:en"
export LC_ALL="en_US.UTF-8"

# Upgrade and update Ubuntu, install required packages
apt update && \
apt install -y curl libc6 nano vim time screen openssh-server git python3 unzip

# Run Osmedeus installation script. It should be fine on Linux x86_64 machine.
bash -c "$(curl -fsSL https://raw.githubusercontent.com/osmedeus/osmedeus-base/master/install.sh)"

# Assume that the script and the setup directory are in the same directory
chmod +x ./osmedeus/setup/install.sh
bash ./osmedeus/setup/install.sh

# Copy configuration file and directories
# Replace the /path/to with your actual paths
cp ./osmedeus/config.yaml /root/.osmedeus/config.yaml
cp -r ./osmedeus/osmedeus-base/workflow/ /root/osmedeus-base/
cp -r ./osmedeus/osmedeus-base/data/ /root/osmedeus-base/d
chmod +x ./osmedeus/osmedeus-base/binaries/*
cp -r ./osmedeus/osmedeus-base/binaries/ /root/osmedeus-base/
