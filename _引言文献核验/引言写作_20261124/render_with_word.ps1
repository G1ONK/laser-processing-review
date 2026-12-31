$ErrorActionPreference = 'Stop'
$taskInput = 'D:\综述-三要素\综述引言初稿_GBT7714.docx'
$taskOutDir = 'D:\综述-三要素\_引言文献核验\引言写作_20261124\render_qa'
$taskPdf = Join-Path $taskOutDir '综述引言初稿_GBT7714.pdf'
New-Item -ItemType Directory -Path $taskOutDir -Force | Out-Null
$taskApplication = $null
$taskDocument = $null
try {
    $taskApplication = New-Object -ComObject Word.Application
    $taskApplication.Visible = $false
    $taskApplication.DisplayAlerts = 0
    $taskApplication.AutomationSecurity = 3
    $taskDocument = $taskApplication.Documents.Open($taskInput, $false, $true)
    $taskDocument.Repaginate()
    $taskDocument.Fields.Update() | Out-Null
    $taskPages = $taskDocument.ComputeStatistics(2)
    $taskDocument.ExportAsFixedFormat($taskPdf, 17)
    [pscustomobject]@{pages=$taskPages;pdf=$taskPdf;renderer='Microsoft Word native PDF export';inputReadOnly=$true} | ConvertTo-Json -Compress
} finally {
    if ($null -ne $taskDocument) { $taskDocument.Close(0) }
    if ($null -ne $taskApplication) { $taskApplication.Quit(0) }
    if ($null -ne $taskDocument) { [System.Runtime.InteropServices.Marshal]::ReleaseComObject($taskDocument) | Out-Null }
    if ($null -ne $taskApplication) { [System.Runtime.InteropServices.Marshal]::ReleaseComObject($taskApplication) | Out-Null }
}
