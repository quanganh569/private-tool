#!/usr/bin/python3

import sys
import glob
import os
import re


def is_digit_sequence(word):
    return all(part.isdigit() for part in word.split('-'))

def is_image_size(word):
    return 'x' in word and all(part.isdigit() for part in word.split('x'))

def is_potential_base64(word):
    return '/' in word and len(word) % 4 == 0

def is_unicode_sequence(word):
    return re.match(r'u[0-9A-Fa-f]{4}$', word)

def is_hex_color(word):
    return re.match(r'^[0-9a-fA-F]{3}$|^[0-9a-fA-F]{6}$', word)

def is_nonsense(word):
    return re.match(r'.*_{2,4}.*', word)


def get_content_type(file_path):
    with open(file_path, 'r', encoding='latin-1') as f:
        for line in f:
            if line.startswith('Content-Type:'):
                return line.strip().split(': ')[1].lower()
    return None

def extract_script_content(file_path,content_type):
    with open(file_path, 'r', encoding='latin-1') as f:
        contents = f.read()

    if 'html' in content_type:
        pattern = "<script[^>]*>(.*?)</script>"
        script_contents = re.findall(pattern, contents, re.DOTALL | re.IGNORECASE)
        if script_contents: script_contents = '\n'.join(script_contents)
        else: script_contents = ''
    elif content_type == 'text':
        script_contents = contents
    else:
        # get http response body,
        # do not use \r\n, since open(...,'r') will do that
        script_contents = contents.split('\n\n')[3]

    return script_contents

def extract_keywords(content):
    words = re.findall(r'\b[a-zA-Z_-]{1,15}\b', content)
    # remove words that is all digit numbers
    filtered_words = []
    for word in words:
        if not (is_digit_sequence(word) or is_image_size(word) or
                is_potential_base64(word) or is_unicode_sequence(word) or
                is_nonsense(word) or is_hex_color(word)):
            # workaround
            if word.endswith('-'):
                word = word[:-1]
            if word.startswith('-'):
                word = word[1:]
            if word != '':
                filtered_words.append(word)

    # Remove duplicates
    filtered_words = list(set(filtered_words))
    
    return filtered_words

def main():
    if len(sys.argv) < 3:
        print("Error: Not enough arguments. Please provide at least 2 arguments.")
        sys.exit(1)

    type_file = sys.argv[1]
    path = sys.argv[2]
    
    WORDLISTS = []

    # Ensure that the path ends with a /
    if not path.endswith("/"):
        path += "/"

    # Use glob to find all .txt files
    files = glob.glob(path + '**/*.txt', recursive=True)
    pattern = re.compile('.*(html|script|json).*',flags=re.IGNORECASE)
    
    # Print the list of files
    for file in files:
        if type_file == 'http':
            content_type = get_content_type(file)
            if content_type != None and pattern.match(content_type):
                script_text = extract_script_content(file,content_type)
                words = extract_keywords(script_text)
                WORDLISTS += words
                
        else:
            script_text = extract_script_content(file,'text')
            words = extract_keywords(script_text)
            WORDLISTS += words

    WORDLISTS = list(set(WORDLISTS))
    print('\n'.join(WORDLISTS))
            

if __name__ == "__main__":
    main()
