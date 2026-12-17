# Skill Programming Lab – 5th Semester Assignment

**Name:** Naren Karthik J  **USN:** 1GA24AI037  
**Department:** Artificial Intelligence & Machine Learning (AIML), Global Academy of Technology  
**Skill Coordinator:** Prof. Anusha Jagadeesh

All solutions are written in Python 3 and read input from standard input in the format given in the assignment.

| # | Problem | File | Time complexity |
|---|---------|------|-----------------|
| 1 | Substring Removal Game | `Q1_substring_removal_game.py` | O(total length) |
| 2 | Robot Power Equalization | `Q2_robot_power_equalization.py` | O(n log n) |
| 3 | Non-Overlapping File Transfers | `Q3_file_transfers.py` | O(n log n) |
| 4 | Infected Chat Threads (findTime) | `Q4_infected_conversations.py` | O(n) |
| 5 | Integer to Roman Numeral | `Q5_roman_numerals.py` | O(n) |

Sample inputs for every problem are in the `tests/` folder (`qX_inputY.txt`).

## How to run (Windows, VS Code terminal / PowerShell)

Open a terminal in this folder. Use `py` to run Python: on this machine
`python` and `python3` open the Microsoft Store instead.

PowerShell does not support `<` for input, so run each program through `cmd /c`:

```powershell
cmd /c "py Q1_substring_removal_game.py < tests\q1_input0.txt"
cmd /c "py Q2_robot_power_equalization.py < tests\q2_input0.txt"
cmd /c "py Q3_file_transfers.py < tests\q3_input0.txt"
cmd /c "py Q4_infected_conversations.py < tests\q4_input0.txt"
cmd /c "py Q5_roman_numerals.py < tests\q5_input0.txt"
```

Change `input0` to `input1` (or `input2` for Q4) to try the other test files.

> Don't use `Get-Content file | py ...` in Windows PowerShell: it adds an invisible
> character at the start of the input and the programs fail with `ValueError`.

### Run every test at once

```powershell
foreach ($q in 1..5) { $prog = (Get-ChildItem "Q${q}_*.py").Name; Get-ChildItem "tests\q${q}_*.txt" | ForEach-Object { "== $prog < $($_.Name)"; cmd /c "py $prog < tests\$($_.Name)" } }
```

### Type your own input

Run the program on its own, type the input, then press **Ctrl+Z** and **Enter** to finish:

```powershell
py Q5_roman_numerals.py
```

### Command Prompt (cmd.exe)

In Command Prompt, `<` works directly:

```bat
py Q1_substring_removal_game.py < tests\q1_input0.txt
```

## Expected output for the sample tests

| Test file | Output |
|-----------|--------|
| `q1_input0.txt` | `Chris` `Alex` `Chris` |
| `q1_input1.txt` | `Alex` |
| `q2_input0.txt` | `6` |
| `q2_input1.txt` | `115` |
| `q3_input0.txt` | `2` |
| `q3_input1.txt` | `2` |
| `q4_input0.txt` | `3` |
| `q4_input1.txt` | `1` |
| `q4_input2.txt` | `0` |
| `q5_input0.txt` | `I` `XLIX` `XXIII` |
| `q5_input1.txt` | `IV` `IX` `MCMXCIV` `M` |
