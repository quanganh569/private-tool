FROM --platform=linux/amd64 ubuntu:20.04
ENV DEBIAN_FRONTEND noninteractive
# RUN sed -i 's/main/main contrib non-free/' /etc/apt/sources.list
ENV LANG="en_US.UTF-8" \
    LANGUAGE="en_US:en" \
    LC_ALL="en_US.UTF-8"
# # Pick specific Ubuntu mirror
# RUN sed -i 's/archive.ubuntu.com/mirror.vietnix.vn/g' /etc/apt/sources.list && \
#     sed -i 's/security.ubuntu.com/mirror.vietnix.vn/g' /etc/apt/sources.list

RUN apt upgrade && apt update && \
    apt install -y curl libc6 nano vim time screen openssh-server git

RUN bash -c "$(curl -fsSL https://raw.githubusercontent.com/osmedeus/osmedeus-base/master/install.sh)"
# RUN apt-get -y autoremove && \
#     apt-get clean && \
#     rm -rf /var/lib/{apt,dpkg,cache,log}

# install custom tools
COPY ./setup/ /root/setup
RUN chmod +x /root/setup/install.sh && bash /root/setup/install.sh

# setup ssh
RUN mkdir -p /var/run/sshd
RUN echo 'PermitRootLogin yes' >> /etc/ssh/sshd_config
RUN echo "root:cyberjutsu"|chpasswd

# copy custom workflows, tools, wordlists
WORKDIR /root
COPY ./config.yaml /root/.osmedeus/config.yaml
COPY ./osmedeus-base/workflow/ osmedeus-base/workflow/
COPY ./osmedeus-base/data/ osmedeus-base/data/
COPY ./osmedeus-base/binaries/ osmedeus-base/binaries/

EXPOSE 8000
CMD ["/usr/sbin/sshd", "-D"]
