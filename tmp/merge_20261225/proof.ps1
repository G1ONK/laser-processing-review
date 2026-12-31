param([string]$Source,[string]$Dest,[int]$Dpi=105)
$ErrorActionPreference='Stop'
$absolute=(Resolve-Path -LiteralPath $Source).Path
$location=(New-Item -ItemType Directory -Force -Path $Dest).FullName
$pdf=Join-Path $location 'proof.pdf'
$word=$null
$doc=$null
try{
 $word=New-Object -ComObject Word.Application
 $word.Visible=$false
 $word.DisplayAlerts=0
 $word.AutomationSecurity=3
 $doc=$word.Documents.Open($absolute,$false,$true,$false)
 $doc.ActiveWindow.View.ShowRevisionsAndComments=$false
 $doc.Repaginate()
 Write-Output ("Fields "+$doc.Fields.Count+" Words "+$doc.Words.Count)
 Write-Output ("Pages "+$doc.ComputeStatistics(2)+" Comments "+$doc.Comments.Count+" Tables "+$doc.Tables.Count)
 $doc.ExportAsFixedFormat($pdf,17,$false,0,0,1,1,0,$true,$true,1,$true,$true,$false)
}finally{
 if ($null -ne $doc) {$doc.Close(0);[void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc)}
 if ($null -ne $word) {$word.Quit(0);[void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word)}
}
if(Test-Path -LiteralPath $pdf){& 'C:/Users/ASUS/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/Library/bin/pdftoppm.exe' -png -r $Dpi $pdf (Join-Path $location 'page')}


