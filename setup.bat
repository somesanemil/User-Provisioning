@echo off
REM =============================================================================
REM User Provisioning System - Windows Setup Script
REM =============================================================================
REM This script sets up the User Provisioning System on Windows
REM Supports both development and production modes

setlocal enabledelayedexpansion

REM Set colors for output (Windows 10+)
set "BLUE=[94m"
set "GREEN=[92m"
set "YELLOW=[93m"
set "RED=[91m"
set "NC=[0m"

REM Function to print colored output
:print_status
echo %BLUE%[INFO]%NC% %~1
goto :eof

:print_success
echo %GREEN%[SUCCESS]%NC% %~1
goto :eof

:print_warning
echo %YELLOW%[WARNING]%NC% %~1
goto :eof

:print_error
echo %RED%[ERROR]%NC% %~1
goto :eof

REM Function to check if command exists
:command_exists
where %1 >nul 2>&1
if %errorlevel% equ 0 (
    exit /b 0
) else (
    exit /b 1
)

REM Function to check Docker installation
:check_docker
call :print_status "Checking Docker installation..."
call :command_exists docker
if %errorlevel% neq 0 (
    call :print_error "Docker is not installed. Please install Docker Desktop first."
    call :print_status "Visit: https://docs.docker.com/desktop/install/windows/"
    exit /b 1
)

REM Check if Docker daemon is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    call :print_error "Docker daemon is not running. Please start Docker Desktop."
    exit /b 1
)

call :print_success "Docker is installed and running"
goto :eof

REM Function to check Docker Compose
:check_docker_compose
call :print_status "Checking Docker Compose..."

REM Try docker compose (newer syntax) first
docker compose version >nul 2>&1
if %errorlevel% equ 0 (
    set "DOCKER_COMPOSE_CMD=docker compose"
    call :print_success "Docker Compose (new syntax) is available"
    goto :eof
)

REM Try legacy docker-compose
call :command_exists docker-compose
if %errorlevel% equ 0 (
    set "DOCKER_COMPOSE_CMD=docker-compose"
    call :print_success "Docker Compose (legacy syntax) is available"
    goto :eof
)

call :print_error "Docker Compose is not installed. Please install Docker Compose."
call :print_status "Visit: https://docs.docker.com/compose/install/"
exit /b 1

REM Function to setup environment file
:setup_env
call :print_status "Setting up environment configuration..."

if not exist .env (
    if exist env.example (
        copy env.example .env >nul
        call :print_success "Created .env file from template"
        call :print_warning "Please review and update .env file with your configuration"
    ) else (
        call :print_warning "No env.example found. Creating basic .env file..."
        (
            echo # Database Configuration
            echo POSTGRES_DB=provision_db
            echo POSTGRES_USER=postgres
            echo POSTGRES_PASSWORD=password
            echo POSTGRES_PORT=5432
            echo.
            echo # Application Ports
            echo BACKEND_PORT=8000
            echo FRONTEND_PORT=3000
            echo.
            echo # Environment Settings
            echo ENVIRONMENT=development
            echo LOG_LEVEL=info
            echo.
            echo # Frontend Configuration
            echo REACT_APP_API_URL=http://localhost:8000
        ) > .env
        call :print_success "Created basic .env file"
    )
) else (
    call :print_status ".env file already exists"
)
goto :eof

REM Function to stop existing containers
:stop_containers
call :print_status "Stopping any existing containers..."
%DOCKER_COMPOSE_CMD% down -v >nul 2>&1
call :print_success "Stopped existing containers"
goto :eof

REM Function to build and start services
:start_services
set "mode=%~1"
if "%mode%"=="" set "mode=development"

call :print_status "Building and starting services in %mode% mode..."

if "%mode%"=="production" (
    %DOCKER_COMPOSE_CMD% -f docker-compose.prod.yml up --build -d
) else (
    %DOCKER_COMPOSE_CMD% up --build -d
)

call :print_success "Services started successfully"
goto :eof

REM Function to wait for services
:wait_for_services
call :print_status "Waiting for services to be ready..."

REM Wait for PostgreSQL
call :print_status "Waiting for PostgreSQL..."
set "max_attempts=30"
set "attempt=1"

:wait_postgres
%DOCKER_COMPOSE_CMD% exec -T postgres pg_isready -U postgres >nul 2>&1
if %errorlevel% equ 0 (
    call :print_success "PostgreSQL is ready"
    goto :wait_backend
)

if %attempt% geq %max_attempts% (
    call :print_error "PostgreSQL failed to start within expected time"
    %DOCKER_COMPOSE_CMD% logs postgres
    exit /b 1
)

call :print_status "Waiting for PostgreSQL... (attempt %attempt%/%max_attempts%)"
timeout /t 10 /nobreak >nul
set /a attempt+=1
goto :wait_postgres

:wait_backend
REM Wait for Backend
call :print_status "Waiting for Backend API..."
set "attempt=1"

:wait_backend_loop
curl -f http://localhost:8000/health >nul 2>&1
if %errorlevel% equ 0 (
    call :print_success "Backend API is ready"
    goto :wait_frontend
)

if %attempt% geq %max_attempts% (
    call :print_error "Backend API failed to start within expected time"
    %DOCKER_COMPOSE_CMD% logs backend
    exit /b 1
)

call :print_status "Waiting for Backend API... (attempt %attempt%/%max_attempts%)"
timeout /t 10 /nobreak >nul
set /a attempt+=1
goto :wait_backend_loop

:wait_frontend
REM Wait for Frontend
call :print_status "Waiting for Frontend..."
set "attempt=1"

:wait_frontend_loop
curl -f http://localhost:3000 >nul 2>&1
if %errorlevel% equ 0 (
    call :print_success "Frontend is ready"
    goto :eof
)

if %attempt% geq %max_attempts% (
    call :print_error "Frontend failed to start within expected time"
    %DOCKER_COMPOSE_CMD% logs frontend
    exit /b 1
)

call :print_status "Waiting for Frontend... (attempt %attempt%/%max_attempts%)"
timeout /t 10 /nobreak >nul
set /a attempt+=1
goto :wait_frontend_loop

REM Function to check service status
:check_services
call :print_status "Checking service status..."

set "all_healthy=true"

%DOCKER_COMPOSE_CMD% ps postgres | findstr "Up" >nul
if %errorlevel% equ 0 (
    call :print_success "postgres is running"
) else (
    call :print_error "postgres is not running"
    set "all_healthy=false"
)

%DOCKER_COMPOSE_CMD% ps backend | findstr "Up" >nul
if %errorlevel% equ 0 (
    call :print_success "backend is running"
) else (
    call :print_error "backend is not running"
    set "all_healthy=false"
)

%DOCKER_COMPOSE_CMD% ps frontend | findstr "Up" >nul
if %errorlevel% equ 0 (
    call :print_success "frontend is running"
) else (
    call :print_error "frontend is not running"
    set "all_healthy=false"
)

if "%all_healthy%"=="false" (
    call :print_error "Some services failed to start"
    %DOCKER_COMPOSE_CMD% logs
    exit /b 1
)
goto :eof

REM Function to display final information
:display_info
set "mode=%~1"
if "%mode%"=="" set "mode=development"

echo.
echo 🎉 Setup completed successfully!
echo.
echo 📱 Access the application:

if "%mode%"=="production" (
    echo    Frontend: http://localhost:80
    echo    Backend API: http://localhost:8000
) else (
    echo    Frontend: http://localhost:3000
    echo    Backend API: http://localhost:8000
)

echo    API Documentation: http://localhost:8000/docs
echo.
echo 📋 Next steps:
echo    1. Open the frontend URL in your browser
echo    2. Click 'Seed Data' to populate sample data
echo    3. Start adding users!
echo.
echo 🛠️  Useful commands:
echo    View logs: %DOCKER_COMPOSE_CMD% logs -f
echo    Stop services: %DOCKER_COMPOSE_CMD% down
echo    Restart services: %DOCKER_COMPOSE_CMD% restart
echo    Update services: %DOCKER_COMPOSE_CMD% up --build -d
echo.
echo 📁 Project files:
echo    Environment config: .env
echo    Docker Compose: docker-compose.yml
echo    Production config: docker-compose.prod.yml
echo.
goto :eof

REM Function to show help
:show_help
echo Usage: %~nx0 [OPTIONS]
echo.
echo Options:
echo   -h, --help          Show this help message
echo   -p, --production    Deploy in production mode
echo   -d, --development   Deploy in development mode (default)
echo   -c, --clean         Clean up existing containers and volumes
echo   -s, --status        Show service status
echo.
echo Examples:
echo   %~nx0                  # Setup in development mode
echo   %~nx0 --production     # Setup in production mode
echo   %~nx0 --clean          # Clean up and setup fresh
echo.
goto :eof

REM Function to clean up
:cleanup
call :print_status "Cleaning up existing containers and volumes..."
%DOCKER_COMPOSE_CMD% down -v --remove-orphans >nul 2>&1
%DOCKER_COMPOSE_CMD% -f docker-compose.prod.yml down -v --remove-orphans >nul 2>&1
call :print_success "Cleanup completed"
goto :eof

REM Function to show status
:show_status
call :print_status "Service Status:"
%DOCKER_COMPOSE_CMD% ps
echo.
call :print_status "Recent Logs:"
%DOCKER_COMPOSE_CMD% logs --tail=20
goto :eof

REM Main script
set "mode=development"
set "clean=false"
set "status=false"

REM Parse command line arguments
:parse_args
if "%~1"=="" goto :main
if "%~1"=="-h" goto :show_help
if "%~1"=="--help" goto :show_help
if "%~1"=="-p" (
    set "mode=production"
    shift
    goto :parse_args
)
if "%~1"=="--production" (
    set "mode=production"
    shift
    goto :parse_args
)
if "%~1"=="-d" (
    set "mode=development"
    shift
    goto :parse_args
)
if "%~1"=="--development" (
    set "mode=development"
    shift
    goto :parse_args
)
if "%~1"=="-c" (
    set "clean=true"
    shift
    goto :parse_args
)
if "%~1"=="--clean" (
    set "clean=true"
    shift
    goto :parse_args
)
if "%~1"=="-s" (
    set "status=true"
    shift
    goto :parse_args
)
if "%~1"=="--status" (
    set "status=true"
    shift
    goto :parse_args
)
call :print_error "Unknown option: %~1"
call :show_help
exit /b 1

:main
echo 🚀 User Provisioning System Setup
echo ==================================
echo OS: Windows
echo Mode: %mode%
echo.

REM Check prerequisites
call :check_docker
if %errorlevel% neq 0 exit /b 1

call :check_docker_compose
if %errorlevel% neq 0 exit /b 1

REM Setup environment
call :setup_env

REM Handle status check
if "%status%"=="true" (
    call :show_status
    exit /b 0
)

REM Handle cleanup
if "%clean%"=="true" (
    call :cleanup
)

REM Stop existing containers
call :stop_containers

REM Start services
call :start_services "%mode%"

REM Wait for services
call :wait_for_services

REM Check service status
call :check_services

REM Display final information
call :display_info "%mode%"

endlocal 