#!/usr/bin/env python3
"""
Script tiện ích để chuyển đổi hàng loạt PDF sang EPUB
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from pdf_to_epub.cli import convert
import click

@click.command()
@click.option('--list-file', '-l', default='pdf/export_pdf.txt', help='File danh sách PDF (mặc định: pdf/export_pdf.txt)')
@click.option('--title', '-t', help='Tiêu đề mặc định cho tất cả sách')
@click.option('--author', '-a', help='Tác giả mặc định cho tất cả sách')
def batch_convert_main(list_file, title, author):
    """Chuyển đổi hàng loạt PDF sang EPUB từ file danh sách"""
    
    # Gọi hàm convert với batch mode
    ctx = click.Context(convert)
    ctx.invoke(convert, 
               pdf_file=None, 
               output=None, 
               title=title, 
               author=author, 
               info=False, 
               batch=True, 
               list_file=list_file)

if __name__ == '__main__':
    batch_convert_main()