# Search input validation

The example converts console input using int(). Non-integer text and an empty input raise ValueError before either search runs. A future CLI improvement could catch that exception, explain the required integer format and retry. Test positive IDs, surrounding whitespace, empty input and alphabetic input separately. No CLI behavior is changed by this note.
