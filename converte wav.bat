for %%i in (*.flac) do start cmd.exe @cmd /k "ffmpeg  -i "%%i" -y "%%~ni.wav"
exit