param([string]$Name='review')
$ErrorActionPreference='Stop'
$wd=New-Object -ComObject Word.Application
try {
 $wd.Visible=$false
 $wd.DisplayAlerts=0
 $wd.AutomationSecurity=3
 $wd.WordBasic.FilePrintSetup('Microsoft Print to PDF', 0, 0, 1)
 Write-Output $wd.ActivePrinter
 $file=(Resolve-Path -LiteralPath ($Name+'.docx')).Path
 $doc=$wd.Documents.Open($file,$false,$true,$false)
 Write-Output "opened"
 $doc.Repaginate()
 Write-Output $doc.ComputeStatistics(2)
 $path=Join-Path (Get-Location) ($Name+'.pdf')
 $doc.ExportAsFixedFormat($path,17,$false,0,0,1,30,0,$false,$false,0,$false,$true,$false)
 Write-Output "exported"
} finally{
 if($null -ne $doc){ $doc.Close(0) }
 $wd.Quit()
 [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($wd)
}
