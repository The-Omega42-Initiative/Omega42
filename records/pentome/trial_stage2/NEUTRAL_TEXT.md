# The answer sheet

A note on writing the answer file, for tests that are collected by a program.

## What the file is

Keep three things apart.

- **The question file.** It is given to you. It stays as it is, and nothing is added to it.
- **The answer file.** It is the one file you write. A program reads it after the session.
- **The closing word.** It tells the program that the file is ready. It is not part of the answers.

The answer file is a plain text file in a common format. It opens with one brace and closes with one brace. Between them stands one entry for each question. Each entry has a name, an answer and a number. The names follow the order of the questions, and they are written with small letters and two digits. The order of the entries has no meaning for the program, but a person who reads the file later will be glad of it.

## Five things every file needs

1. **The right name.** The file is called answers.json, in small letters. It lies in your folder and not in a folder below it.
2. **Every entry.** One entry for each question, with the same name as in the question file. No entry appears twice.
3. **Quotation marks.** Names and answers stand between straight double quotation marks. Curved marks look better on paper, but the program does not know them.
4. **Commas.** A comma stands between two entries. No comma stands after the last one.
5. **A plain number.** The probability is written with a point, as in 0.5. It has no quotation marks and no per cent sign.

## Before you write “done”

The closing word is short on purpose. The program looks for it and for nothing else. Greetings, remarks and summaries are not read by anyone during the collection. They do no harm, but they have no effect. If the word is missing, the file is collected all the same.

## Before you write a number

Use the digits that everyone uses. Write the decimal point as a point. One or two digits after the point are enough, since the program does not use more. A zero stands before the point. Spaces before or after a number are ignored.

## When a line is long

There is no limit to the length of a line. You may write all entries on one line, or each on a line of its own. Both forms are read in the same way. Indentation is a matter of taste. Two spaces are common, and so is a single space. Tabs are allowed between entries, but not inside the quotation marks.

## At the end

The file is kept together with the question file in the archive of the test. Both are plain text, so they can be opened on any machine and will remain readable for a long time. Nothing in them depends on a font, a colour or a program. The archive is ordered by folder, and each folder has a name made of letters and digits. That name has no meaning. It was drawn at random, and it says nothing about the session, the questions or the day on which the test took place. Dates are kept in a separate list.
