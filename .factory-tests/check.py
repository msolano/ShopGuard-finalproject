import re, json
from pathlib import Path
import unittest

class Docs(unittest.TestCase):
    text = Path('readme.md').read_text()
    def test_contents(self):
        headings = re.findall(r'^## (.+)$',self.text,re.M)
        slugs = {'#'+re.sub(r'[^\w -]', '', h.lower()).replace(' ','-') for h in headings}
        links = re.findall(r'\]\((#[^)]*)\)',self.text)
        self.assertGreaterEqual(len(links),8)
        self.assertFalse(set(links)-slugs,set(links)-slugs)
        for index in range(8):
            section, = Path('secciones').glob(f'{index}-*.md')
            self.assertTrue(section.read_text().strip())
    def test_examples(self):
        examples = re.findall(r'```json\s*\n(.*?)\n```',self.text,re.S)
        self.assertTrue(examples)
        for example in examples:
            data = json.loads(example)
            if 'alertas' in data:
                self.assertEqual(len(data['alertas']),data['total'])

unittest.main()
