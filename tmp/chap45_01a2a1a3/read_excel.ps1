param([string]$Book='result.xlsx')
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$path = (Resolve-Path -LiteralPath $Book).Path
$xl = $null
$wb = $null
try {
 $xl = New-Object -ComObject Excel.Application
 $xl.Visible=$false
 $xl.DisplayAlerts=$false
 $xl.AskToUpdateLinks=$false
 $xl.AutomationSecurity=3
 $xl.EnableEvents=$false
 $wb = $xl.Workbooks.Open($path,0,$true)
 if(-not $wb.ReadOnly) {throw 'Expected read-only workbook'}
 $xl.CalculateFull()
 Write-Output "Excel $($xl.Version), workbook read-only $($wb.ReadOnly), sheets $($wb.Worksheets.Count), saved $($wb.Saved)"
 $rows=0
 for($i=1;$i -le $wb.Worksheets.Count;$i++){
   $ws=$wb.Worksheets.Item($i)
   $rg=$ws.UsedRange
   $filter=if($ws.ListObjects.Count -gt 0){[string]$ws.ListObjects.Item(1).Range.Address($false,$false)+'/'+[string]$ws.ListObjects.Item(1).ShowAutoFilter}else{"--"}
   Write-Output "Sheet $i $($ws.Name) $($rg.Address($false,$false)) $filter"
   $rows+=$rg.Rows.Count
 }
 $cells=@(
  @(1,'D14','15'),@(1,'F14','30'),@(1,'D17','22'),@(1,'D19','28'),@(1,'D20','2'),@(1,'D21','4'),@(1,'F11','0'),@(2,'K2','原文 3'),
  @(8,'L9','实测 Ra 最低'),@(8,'L11','实测 MRR 最高'),@(10,'M3','DOI 17'),@(11,'B100','重复'),@(1,'C31','离线检索页'),@(4,'A7','5'),@(1,'C34','加工工况'),@(7,'A91','11')
 )
 foreach($v in $cells){
  $cell=$wb.Worksheets.Item([int]$v[0]).Range([string]$v[1])
  $text=[string]$cell.Text
  Write-Output "$($v[0]) $($v[1]) $text"
  if($text -ne $v[2]){throw "wrong result: $text"}
 }
 if ($wb.Worksheets.Count -ne 11) {throw 'worksheet count'}
 Write-Output "Excel read and calculation checks OK, rows $rows"
}
finally{
 if ($wb) {$wb.Close($false);$null=[System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($wb)}
 if ($xl) {$xl.Quit();$null=[System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($xl)}
 [GC]::Collect();[GC]::WaitForPendingFinalizers()
}
