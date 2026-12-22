param(
    [string]$PptxPath = "$PSScriptRoot\TMU_PhD_Defense_RS-DRL_Persian.pptx",
    [string]$PdfPath = "$PSScriptRoot\TMU_PhD_Defense_RS-DRL_Persian.pdf",
    [string]$RendersDir = "$PSScriptRoot\qa_renders",
    [int]$Width = 1920,
    [int]$Height = 1080
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path $PptxPath)) {
    throw "PPTX file not found: $PptxPath"
}

if (Test-Path $RendersDir) {
    Remove-Item -Path $RendersDir -Recurse -Force
}
New-Item -ItemType Directory -Path $RendersDir -Force | Out-Null

$ppt = $null
$pres = $null
try {
    $ppt = New-Object -ComObject PowerPoint.Application
    # Open read-write, without window (msoFalse=0, msoTrue=-1)
    # Use ReadOnly=$false so we can check Save cleanly if needed, WithWindow=$false
    $pres = $ppt.Presentations.Open($PptxPath, 0, 0, 0)
    $slideCount = $pres.Slides.Count
    Write-Host "Opened presentation: $slideCount slides"

    # Export exact visual backup PDF (ppSaveAsPDF = 32)
    $pres.SaveAs($PdfPath, 32)
    Write-Host "Exported PDF: $PdfPath"

    # Export every slide to crisp PNG
    for ($i = 1; $i -le $slideCount; $i++) {
        $num = $i.ToString("00")
        $outPng = Join-Path $RendersDir "slide_$num.png"
        $pres.Slides.Item($i).Export($outPng, "PNG", $Width, $Height)
    }
    Write-Host "Exported $slideCount PNG slides to $RendersDir"
}
finally {
    if ($pres -ne $null) {
        $pres.Close()
        [System.Runtime.Interopservices.Marshal]::ReleaseComObject($pres) | Out-Null
    }
    if ($ppt -ne $null) {
        $ppt.Quit()
        [System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt) | Out-Null
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
