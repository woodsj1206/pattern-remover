# Program Name: pattern-remover
# Author: woodsj1206 (https://github.com/woodsj1206)
# Description: A Python program that removes text matching a regular expression from a file.
# Date Created: 12/3/2026
# Last Modified: 12/5/2026
import os
import re
import argparse


def parse_arguments():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        '--file_path',
        type=str,
        required=True,
        help='Required. Path to the input file that will be modified.'
    )

    parser.add_argument(
        '--pattern',
        type=str,
        required=True,
        help='Required. Regular expression used to identify text to remove from the file.'
    )

    return parser.parse_args()


def main(args):
    if not os.path.exists(args.file_path):
        print('Error:', args.file_path, 'does not exist.')
        return

    try:
        regex = re.compile(args.pattern)
    except Exception as e:
        print('Error:', e)
        return

    try:
        with open(args.file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print('Error:', e)
        return

    content = regex.sub('', content)

    try:
        with open(args.file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception as e:
        print('Error:', e)
        return

    print('Done.')


if __name__ == '__main__':
    args = parse_arguments()
    main(args)
