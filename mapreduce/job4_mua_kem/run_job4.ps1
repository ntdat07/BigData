# Chay Job 4 (Hadoop Streaming) - dem so lan cac cap Ma_SKU duoc mua chung (mua kem)
$ErrorActionPreference = "Stop"

$env:JAVA_HOME = "D:\Java\jdk-11.0.30"
$env:HADOOP_HOME = "D:\HaDoop\hadoop-3.3.6\hadoop-3.3.6"
$env:Path = "$env:JAVA_HOME\bin;$env:HADOOP_HOME\bin;$env:HADOOP_HOME\sbin;$env:Path"

$PROJECT = "D:\DoAn\changagoidem-bigdata"
$PROJECT_FS = $PROJECT -replace '\\', '/'
$STREAMING_JAR = "$env:HADOOP_HOME\share\hadoop\tools\lib\hadoop-streaming-3.3.6.jar"
$PYTHON = "$PROJECT\.venv\Scripts\python.exe"

$HDFS_INPUT = "/user/bigdata/orders/orders.jsonl"
$HDFS_OUTPUT = "/user/bigdata/output/job4_mua_kem"

Write-Output "=== 1. Xuat orders tu MongoDB ra JSON Lines ==="
Push-Location $PROJECT
& $PYTHON "etl\export_orders_jsonl.py"
Pop-Location

Write-Output "`n=== 2. Dua len HDFS ==="
hdfs dfs -mkdir -p /user/bigdata/orders
hdfs dfs -put -f "$PROJECT\data\orders.jsonl" $HDFS_INPUT
hdfs dfs -rm -r -f $HDFS_OUTPUT

Write-Output "`n=== 3. Chay Hadoop Streaming Job 4 ==="
$FILES_ARG = '"' + "file:///$PROJECT_FS/mapreduce/job4_mua_kem/mapper.py,file:///$PROJECT_FS/mapreduce/job4_mua_kem/reducer.py" + '"'
$ErrorActionPreference = "Continue"
hadoop jar $STREAMING_JAR `
  -D mapreduce.job.reduces=2 `
  -files $FILES_ARG `
  -mapper "$PYTHON mapper.py" `
  -combiner "$PYTHON reducer.py" `
  -reducer "$PYTHON reducer.py" `
  -input $HDFS_INPUT `
  -output $HDFS_OUTPUT
$jobExitCode = $LASTEXITCODE
$ErrorActionPreference = "Stop"
if ($jobExitCode -ne 0) {
  throw "Hadoop Streaming Job 4 that bai voi exit code $jobExitCode"
}

Write-Output "`n=== 4. Ket qua (10 dong dau) ==="
$ErrorActionPreference = "Continue"
$result = hdfs dfs -cat "$HDFS_OUTPUT/part-*" 2>&1
$ErrorActionPreference = "Stop"
$result | Select-Object -First 10
