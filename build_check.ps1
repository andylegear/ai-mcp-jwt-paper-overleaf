Set-Location C:\dev\aiMcpResearch\paperEaseMcp
pdflatex -interaction=nonstopmode main.tex | Out-Null
bibtex main | Out-File -Encoding utf8 bibtex_out.txt
pdflatex -interaction=nonstopmode main.tex | Out-Null
pdflatex -interaction=nonstopmode main.tex | Out-Null
Write-Output "--- pages / errors / warnings"
Select-String main.log -Pattern 'Output written|^!|Undefined|undefined|Overfull \\hbox \((\d{2,}|[5-9])|Float too large|Missing' | ForEach-Object { $_.Line } | Select-Object -First 40
Select-String bibtex_out.txt -Pattern 'Warning|error' | ForEach-Object { $_.Line } | Select-Object -First 15
