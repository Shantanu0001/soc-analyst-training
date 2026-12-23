#Requires -Version 5.1
# Read-only, local summary. Use a session that can read the Sysmon channel.
[CmdletBinding()]
param([ValidateRange(1,168)][int]$Hours = 24)
$ErrorActionPreference = 'Stop'
$channel = 'Microsoft-Windows-Sysmon/Operational'
$meta = Get-WinEvent -ListLog $channel -ErrorAction Stop
if (-not $meta.IsEnabled) { throw 'Sysmon channel is disabled.' }
$to = Get-Date
$from = $to.AddHours(-$Hours)
$filter = @{ LogName = $channel; StartTime = $from; EndTime = $to }
$byId = @{}
$total = [long]0
$hour = [long]0
$newest = $null
$oldest = $null
try {
    Get-WinEvent -FilterHashtable $filter -ErrorAction Stop | ForEach-Object {
        $eventItem = $_
        if ($null -eq $newest) {
            $newest = $eventItem.TimeCreated
            $cutoff = $newest.AddHours(-1)
        }
        $oldest = $eventItem.TimeCreated
        $number = [int]$eventItem.Id
        if (-not $byId.ContainsKey($number)) {
            $byId[$number] = [pscustomobject]@{
                Id = $number
                Count = 0
                XmlBytes = [long]0
                FinalHour = 0
            }
        }
        $size = [Text.Encoding]::UTF8.GetByteCount($eventItem.ToXml())
        $byId[$number].Count++
        $byId[$number].XmlBytes += $size
        $total += $size
        if ($oldest -ge $cutoff) {
            $byId[$number].FinalHour++
            $hour += $size
        }
    }
}
catch {
    if ($_.FullyQualifiedErrorId -like 'NoMatchingEventsFound*') {
        Write-Warning 'The readable channel returned no matches for the selected window.'
        return
    }
    throw
}
if ($null -eq $newest) { throw 'No dated records were returned.' }
$byId.Values | Sort-Object Id | Format-Table -AutoSize
[pscustomobject]@{
    RequestedStart = $from
    RequestedEnd = $to
    Oldest = $oldest
    Newest = $newest
    TimeZone = [TimeZoneInfo]::Local.Id
    Count = ($byId.Values | Measure-Object -Property Count -Sum).Sum
    EstimatedXmlMiB = [math]::Round($total / 1MB, 3)
    FinalHourCount = ($byId.Values | Measure-Object -Property FinalHour -Sum).Sum
    FinalHourXmlMiB = [math]::Round($hour / 1MB, 3)
    HourSpanned = ($oldest -le $cutoff)
} | Format-List
