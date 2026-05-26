@echo off
echo ========================================
echo TRAIN MANAGEMENT SYSTEM - COMPILER
echo ========================================
echo.

REM Check if g++ is available
where g++ >nul 2>&1
if %errorlevel% == 0 (
    echo Found g++ compiler
    echo Compiling...
    g++ -std=c++11 train_management_system.cpp -o train_management_system.exe
    if %errorlevel% == 0 (
        echo Compilation successful!
        echo.
        echo Running the program...
        echo ========================================
        train_management_system.exe
    ) else (
        echo Compilation failed!
    )
    goto end
)

REM Check if clang++ is available
where clang++ >nul 2>&1
if %errorlevel% == 0 (
    echo Found clang++ compiler
    echo Compiling...
    clang++ -std=c++11 train_management_system.cpp -o train_management_system.exe
    if %errorlevel% == 0 (
        echo Compilation successful!
        echo.
        echo Running the program...
        echo ========================================
        train_management_system.exe
    ) else (
        echo Compilation failed!
    )
    goto end
)

echo No compatible compiler found!
echo.
echo Please install one of the following:
echo 1. MinGW-w64 (includes g++)
echo 2. LLVM (includes clang++)
echo 3. Visual Studio with C++ tools
echo.
echo Alternatively, use an online C++ compiler:
echo - https://repl.it
echo - https://onlinegdb.com
echo - https://programiz.com

:end
echo.
pause