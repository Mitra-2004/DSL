# Search input validation

The example converts console input using int(). Non-integer text and an empty input raise ValueError before either search runs. A future CLI improvement could catch that exception, explain the required integer format and retry. Test positive IDs, surrounding whitespace, empty input and alphabetic input separately. No CLI behavior is changed by this note.

## Retry example

```python
while True:
    try:
        target = int(input('Customer ID: '))
        break
    except ValueError:
        print('Enter a whole number.')
```

EOF raises `EOFError`, not `ValueError`; a non-interactive caller should handle it separately. Fractional strings such as `2.5` are rejected rather than rounded.
