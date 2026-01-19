**Text File Analyzer**
=======================

A Python project to analyze text files, providing word counts, character counts, and more.

### Features

* Analyze multiple text files simultaneously
* Calculate word count, character count, line count, and average word length
* Handle large file sizes efficiently
* Support for CSV and JSON input/output formats

### Installation

```bash
pip install -r requirements.txt
```

### Usage Examples

```python
# Basic usage
from text_analyzer import TextAnalyzer

analyzer = TextAnalyzer('example.txt')
print(analyzer.get_word_count())  # Output: 100
print(analyzer.get_character_count())  # Output: 5000

# Analyze multiple files at once
files = ['file1.txt', 'file2.txt']
analyzer = TextAnalyzer(files)
for file in files:
    print(f"File: {file}")
    print(f"Word count: {analyzer.get_word_count(file)}")
```

### Requirements

* Python 3.8+
* No external dependencies required

### Project Structure

`text_analyzer/`
|--- `__init__.py`
|--- `text_analyzer.py`
|--- `requirements.txt`
|--- `README.md` (this file)

For more information, visit our GitHub repository: [https://github.com/your-username/text-analyzer](https://github.com/your-username/text-analyzer)