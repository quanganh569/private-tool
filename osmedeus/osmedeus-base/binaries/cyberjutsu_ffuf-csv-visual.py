#!/usr/bin/python3

from __future__ import print_function
from tabulate import tabulate
import re
import glob
import sys
import os
from urllib.parse import urlparse,unwrap
import argparse


parser = argparse.ArgumentParser(description='Process output of ffuf csv')
parser.add_argument('files', metavar='N', type=str, nargs='+', help='http files')
parser.add_argument('--output', type=str, help='output file')
parser.add_argument('--column', type=int, help='column to display', default=1)

args = parser.parse_args()

THRESHOLD_JUNK = 20

class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    CWHITE  = '\33[37m'
    CBLACK  = '\33[30m'

ansi_escape_8bit = re.compile(br'''
    (?: # either 7-bit C1, two bytes, ESC Fe (omitting CSI)
        \x1B
        [@-Z\\-_]
    |   # or a single 8-bit byte Fe (omitting CSI)
            [\x80-\x9A\x9C-\x9F]
    |   # or CSI + control codes
        (?: # 7-bit CSI, ESC [ 
            \x1B\[
        |   # 8-bit CSI, 9B
            \x9B
        )
        [0-?]*  # Parameter bytes
        [ -/]*  # Intermediate bytes
        [@-~]   # Final byte
    )
''', re.VERBOSE)

def debug_print(*args, **kwargs):
    print(*args, file=sys.stderr, **kwargs)

def colorize_status(_status):
    _status = int(_status)
    if _status >= 200 and _status < 300:
        _status = bcolors.OKGREEN+str(_status)+bcolors.ENDC
    elif _status >= 300 and _status < 400:
        _status = bcolors.OKBLUE +str(_status)+bcolors.ENDC
    elif _status >= 400 and _status < 500:
        _status = bcolors.WARNING +str(_status)+bcolors.ENDC
    elif _status >= 500 and _status < 600:
        _status = bcolors.FAIL+str(_status)+bcolors.ENDC
    return _status
    
def colored_background(r, g, b, text):
    return f'\033[48;2;{r};{g};{b}m{text}'

# def colored_background(r, g, b, text):
#     return f'\033[48;2;{r};{g};{b}m{text}\033[0m'

GLOBAL_TABLE = {}
files = []
if args.output != None:
    HTTP_RESULT_FILE = open(args.output, 'w')
else:
    HTTP_RESULT_FILE = None

if len(args.files) > 0:
    for f in args.files:
        if os.path.isfile(f):
            files.append(f)
        elif os.path.isdir(f):
            files += [x.path for x in os.scandir(f)]
else:
    files = [x.path for x in os.scandir("./")]


for f in files:
    content = open(f,'rb').read()
    result = ansi_escape_8bit.sub(b'', content).split(b"\n")
    result = list(set(result))


    debug_print("Processing file:", f, "({} lines)".format(len(result)))
    GROUP_TABLE_KEYSTATUS = {}
    

    for r in result:
        r = r.decode('latin-1')
        parts = r.split(',')


        if len(parts) < 8:
            continue

        try:
            parts_url = urlparse(parts[1])
            _host = '{}://{}'.format(parts_url.scheme,parts_url.netloc)
            _path = parts[args.column]
            _status = int(parts[4])
            _size = int(parts[5])
            _words = int(parts[6])
            _lines = int(parts[7])
        except:
            continue

        # print(_host,_path,status,_size,_words,_lines, file=sys.stderr)

        KEY_TABLE = "{},{},{},{}".format(_status,_size,_words,_lines)

        if _host not in GLOBAL_TABLE:
            GLOBAL_TABLE[_host] = []

        if KEY_TABLE not in GROUP_TABLE_KEYSTATUS:
            GROUP_TABLE_KEYSTATUS[KEY_TABLE] = {}

        if _host not in GROUP_TABLE_KEYSTATUS[KEY_TABLE]:
            GROUP_TABLE_KEYSTATUS[KEY_TABLE][_host] = []

        normalize_path = _path
        while '{}//'.format(_host) in normalize_path:
            normalize_path = normalize_path.replace(
                '{}//'.format(_host),
                '{}/'.format(_host)
            )

        if normalize_path not in GROUP_TABLE_KEYSTATUS[KEY_TABLE][_host]:
            GROUP_TABLE_KEYSTATUS[KEY_TABLE][_host].append(normalize_path)

    # GROUP_TABLE_KEYSTATUS[KEY_TABLE] = list(set(GROUP_TABLE_KEYSTATUS[KEY_TABLE]))
    
    

    for each_group in GROUP_TABLE_KEYSTATUS:



        values = each_group.split(",")
        _status = values[0]
        _size = values[1]
        _words = values[2]
        _lines = values[3]
        _status = int(_status)

        for each_host in GROUP_TABLE_KEYSTATUS[each_group]:
            _urls_by_host = GROUP_TABLE_KEYSTATUS[each_group][each_host]
            parts_url = urlparse(_urls_by_host[0])
            _data = ""

            for u in _urls_by_host[:THRESHOLD_JUNK]:
                _data += u+"\n"
                if HTTP_RESULT_FILE:
                    HTTP_RESULT_FILE.write(u+"\n")

            # if len(GROUP_TABLE_KEYSTATUS[each_group]) > 1:
            #     # Tuc la co thang host khac cung cap key group
            #     tmp = ''
            #     for h in GROUP_TABLE_KEYSTATUS[each_group]:
            #         tmp += "\t\n".join(GROUP_TABLE_KEYSTATUS[each_group][h][:5])
            #         tmp += "\n-\n"
                    
            #     _data += "\n#### Likely got same response to: \n{}\n\n".format(
            #         tmp
            #     )


            if len(_urls_by_host) > 1: _data +="\n>>>>>>>>"
            GLOBAL_TABLE[each_host].append(
                tuple([
                _status,
                _data,
                _size,_words,_lines
            ]))

debug_print("Processing file done")

if HTTP_RESULT_FILE: HTTP_RESULT_FILE.close()

for h in GLOBAL_TABLE:
    GLOBAL_TABLE[h] = sorted(
        list(set(GLOBAL_TABLE[h])),
        key=lambda x: (urlparse(x[1]).netloc, x[0], x[1] )
    ) # Sort by status and size

    # color
    # for i in range(len(GLOBAL_TABLE[h])):
    #     GLOBAL_TABLE[h][i] = list(GLOBAL_TABLE[h][i])
    #     GLOBAL_TABLE[h][i][0] = colorize_status(GLOBAL_TABLE[h][i][0])
        # if i % 2 == 0:
        #     # print('color')
        #     GLOBAL_TABLE[h][i][1] = bcolors.CBLACK + colored_background(
        #         0xd7,0xd7,0xd7,
        #         GLOBAL_TABLE[h][i][1]
        #     )
        #     GLOBAL_TABLE[h][i][4] = GLOBAL_TABLE[h][i][4] + bcolors.ENDC + "\033[0m"
    
    if len(GLOBAL_TABLE[h]) > 0:
        print("{}{}{}\n".format("###  ",h,"  ###").center(120))
        GLOBAL_TABLE[h].insert(0, ["Status","URL","Size","Words","Line"])
        print(tabulate(GLOBAL_TABLE[h]))
        print("\n\n")
