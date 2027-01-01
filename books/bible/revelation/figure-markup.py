"""Convert the chapter's Markdown art into marked figure content for XeLaTeX.

Keep the description in the Markdown source. PDF marked content alone does
not add a structure tree or establish screen-reader compatibility.
"""
import re
import sys

IMAGE = re.compile(r'!\[([^\]]+)\]\((figures/[-a-z0-9]+\.jpg)\)\{width=([0-9.]+in)\}')


def figure(alt, path, width):
    label = ('\ufeff' + alt).encode('utf-16-be').hex()
    return (r'\special{pdf:content /Figure << /Alt <' + label + r'> >> BDC}'
            + r'\includegraphics[width=' + width + ']{' + path + '}'
            + r'\special{pdf:content EMC}')


if __name__ == '__main__':
    for line in sys.stdin:
        match = IMAGE.fullmatch(line.rstrip())
        if match:
            print(figure(*match.groups()))
        elif line.startswith('![') and '](figures/' in line:
            raise SystemExit('Expected a local JPEG, image description and width')
        else:
            sys.stdout.write(line)
