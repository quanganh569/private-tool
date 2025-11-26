# global stuff
BASE_PATH="$HOME/osmedeus-base"
BINARIES_PATH="$BASE_PATH/binaries"
DATA_PATH="$BASE_PATH/data"
TMP_DIST="/tmp/tmp-binaries"
BAK_DIST="/tmp/bak-osm"
DEFAULT_SHELL="$HOME/.bashrc"
CWD=$(pwd)
PACKGE_MANAGER="apt-get"

SUDO="sudo"
if [ "$(whoami)" == "root" ]; then
    SUDO=""
fi
[ -x "$(command -v apt)" ] && PACKGE_MANAGER="apt"
if [ -f "$HOME/.zshrc" ]; then
    DEFAULT_SHELL="$HOME/.zshrc"
fi

announce() {
    echo -e "\033[1;37m[\033[1;31m+\033[1;37m]\033[1;32m $1 \033[0m"
}

install_banner() {
    echo -e "\033[1;37m[\033[1;34m+\033[1;37m]\033[1;32m Installing $1 \033[0m"
}

download() {
    wget --no-check-certificate -q -O $1 $2
    if [ ! -f "$1" ]; then
        wget --no-check-certificate -q -O $1 $2
    fi
}

extractZip() {
	unzip -q -o -j $1 -d $BINARIES_PATH/
	rm -rf $1
}

extractGz() {
	tar -xf $1 -C $BINARIES_PATH/
	rm -rf $1
}

install_banner "EarlyBird"
download $TMP_DIST/go-earlybird https://github.com/americanexpress/earlybird/releases/download/v3.14.0/go-earlybird-linux
cp $TMP_DIST/go-earlybird $BINARIES_PATH/go-earlybird
cd $TMP_DIST && git clone https://github.com/americanexpress/earlybird
mkdir $HOME/.go-earlybird
cp -R $TMP_DIST/earlybird/config/* $HOME/.go-earlybird

install_banner "Semgrep"
python3 -m pip install semgrep --break-system-packages

install_banner "python3 requirements"
pip3 install tabulate --break-system-packages

install_banner "sqlmap"
apt install -y sqlmap
ln -s `which sqlmap` $BINARIES_PATH/sqlmap

install_banner "alterx"
download $TMP_DIST/alterx.zip https://github.com/projectdiscovery/alterx/releases/download/v0.0.2/alterx_0.0.2_linux_amd64.zip
extractZip $TMP_DIST/alterx.zip

install_banner "waybackurls"
download $TMP_DIST/waybackurls.tgz https://github.com/tomnomnom/waybackurls/releases/download/v0.1.0/waybackurls-linux-amd64-0.1.0.tgz
extractGz $TMP_DIST/waybackurls.tgz

install_banner "uro"
pip3 install uro --break-system-packages
ln -s `which uro` $BINARIES_PATH/uro

install_banner "recollapse"
cd /root/setup
git clone https://github.com/0xacb/recollapse
cd recollapse
pip3 install --user --upgrade -r requirements.txt --break-system-packages
cp ./recollapse $BINARIES_PATH/recollapse

chmod +x -R $BINARIES_PATH
