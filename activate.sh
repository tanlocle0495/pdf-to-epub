#!/bin/bash
# Script để kích hoạt virtual environment

echo "🔧 Kích hoạt Python virtual environment..."
source venv/bin/activate

echo "✅ Virtual environment đã được kích hoạt!"
echo "📦 Python version: $(python --version)"
echo "📍 Python path: $(which python)"
echo ""
echo "🚀 Sử dụng project:"
echo "   python pdf2epub.py input.pdf"
echo "   python pdf2epub.py input.pdf -o output.epub -t 'Tiêu đề' -a 'Tác giả'"
echo "   python pdf2epub.py input.pdf --info"
echo ""
echo "🛑 Để thoát virtual environment, gõ: deactivate"