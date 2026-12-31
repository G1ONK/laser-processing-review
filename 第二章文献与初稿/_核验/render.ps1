$ErrorActionPreference='Stop'
$word=New-Object -ComObject Word.Application
try {
 $word.Visible=$false
 $word.DisplayAlerts=0
 $word.AutomationSecurity=3
 $file=(Get-ChildItem -LiteralPath .. -Filter '*.docx' | Where-Object { $_.Name -notlike '~*' } | Select-Object -First 1).FullName
 $doc=$word.Documents.Open($file,$false,$true,$false)
 $doc.ExportAsFixedFormat((Join-Path (Get-Location) 'render.pdf'),17)
 $doc.ComputeStatistics(2)
} finally {
 if ($null -ne $doc){$doc.Close(0)}
 $word.Quit()
 [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word)
}
