@echo off
setlocal enabledelayedexpansion

rem Navegar a la carpeta donde se encuentra el archivo .bat
cd /d "%~dp0"

rem Iterar a través de los archivos en la carpeta
for %%F in (*.flac) do (
    rem Obtener el nombre de archivo actual
    set "nombre=%%~nxF"
    
    rem Eliminar el prefijo "- " del nombre
    set "nuevo_nombre=!nombre:~2!"
    
    rem Renombrar el archivo con el nuevo nombre
    ren "%%F" "!nuevo_nombre!"
)

echo Terminado.
