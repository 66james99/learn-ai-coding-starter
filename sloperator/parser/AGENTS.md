# Parser conventions

- Use one `Parser` method per grammar rule, named after the rule it implements.
- Make syntax errors describe what token was found, including its lexeme or end of file, alongside what was expected.
