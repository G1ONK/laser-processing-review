$ErrorActionPreference='Stop'
$word=New-Object -ComObject Word.Application
try {
 $word.Visible=$false
 $word.DisplayAlerts=0
 $word.AutomationSecurity=3
 Write-Output "started"
 $file=(Get-ChildItem -LiteralPath .. -Filter '*.docx' | Where-Object { $_.Name -notlike '~*' } | Select-Object -First 1).FullName
 $file=(Resolve-Path review.docx).Path

 $doc=$word.Documents.Open($file,$false,$true,$false)
 Write-Output 'opened'
 $doc.SaveAs2((Join-Path (Get-Location) 'review.pdf'),17)
 Write-Output 'saved'
 $doc.ComputeStatistics(2)
} finally {
 if ($null -ne $doc){$doc.Close(0)}
 $word.Quit()
 [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word)
}
