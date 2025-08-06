#!/bin/bash

# =============================================================================
# User Provisioning System - Setup Script
# =============================================================================
# This script sets up the User Provisioning System on any OS environment
# Supports both development and production modes

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to detect OS
detect_os() {
    case "$(uname -s)" in
        Linux*)     echo "linux";;
        Darwin*)    echo "macos";;
        CYGWIN*)    echo "windows";;
        MINGW*)     echo "windows";;
        *)          echo "unknown";;
    esac
}

# Function to check Docker installation
check_docker() {
    print_status "Checking Docker installation..."
    
    if ! command_exists docker; then
        print_error "Docker is not installed. Please install Docker first."
        print_status "Visit: https://docs.docker.com/get-docker/"
        exit 1
    fi
    
    # Check if Docker daemon is running
    if ! docker info >/dev/null 2>&1; then
        print_error "Docker daemon is not running. Please start Docker."
        exit 1
    fi
    
    print_success "Docker is installed and running"
}

# Function to check Docker Compose
check_docker_compose() {
    print_status "Checking Docker Compose..."
    
    # Try docker compose (newer syntax) first
    if docker compose version >/dev/null 2>&1; then
        DOCKER_COMPOSE_CMD="docker compose"
        print_success "Docker Compose (new syntax) is available"
    elif command_exists docker-compose; then
        DOCKER_COMPOSE_CMD="docker-compose"
        print_success "Docker Compose (legacy syntax) is available"
    else
        print_error "Docker Compose is not installed. Please install Docker Compose."
        print_status "Visit: https://docs.docker.com/compose/install/"
        exit 1
    fi
}

# Function to setup environment file
setup_env() {
    print_status "Setting up environment configuration..."
    
    if [ ! -f .env ]; then
        if [ -f env.example ]; then
            cp env.example .env
            print_success "Created .env file from template"
            print_warning "Please review and update .env file with your configuration"
        else
            print_warning "No env.example found. Creating basic .env file..."
            cat > .env << EOF
# Database Configuration
POSTGRES_DB=provision_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=password
POSTGRES_PORT=5432

# Application Ports
BACKEND_PORT=8000
FRONTEND_PORT=3000

# Environment Settings
ENVIRONMENT=development
LOG_LEVEL=info

# Frontend Configuration
REACT_APP_API_URL=http://localhost:8000
EOF
            print_success "Created basic .env file"
        fi
    else
        print_status ".env file already exists"
    fi
}

# Function to stop existing containers
stop_containers() {
    print_status "Stopping any existing containers..."
    $DOCKER_COMPOSE_CMD down -v 2>/dev/null || true
    print_success "Stopped existing containers"
}

# Function to build and start services
start_services() {
    local mode=${1:-development}
    
    print_status "Building and starting services in $mode mode..."
    
    if [ "$mode" = "production" ]; then
        $DOCKER_COMPOSE_CMD -f docker-compose.prod.yml up --build -d
    else
        $DOCKER_COMPOSE_CMD up --build -d
    fi
    
    print_success "Services started successfully"
}

# Function to wait for services
wait_for_services() {
    print_status "Waiting for services to be ready..."
    
    # Wait for PostgreSQL
    print_status "Waiting for PostgreSQL..."
    local max_attempts=30
    local attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        if $DOCKER_COMPOSE_CMD exec -T postgres pg_isready -U postgres >/dev/null 2>&1; then
            print_success "PostgreSQL is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            print_error "PostgreSQL failed to start within expected time"
            $DOCKER_COMPOSE_CMD logs postgres
            exit 1
        fi
        
        print_status "Waiting for PostgreSQL... (attempt $attempt/$max_attempts)"
        sleep 10
        attempt=$((attempt + 1))
    done
    
    # Wait for Backend
    print_status "Waiting for Backend API..."
    attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        if curl -f http://localhost:8000/health >/dev/null 2>&1; then
            print_success "Backend API is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            print_error "Backend API failed to start within expected time"
            $DOCKER_COMPOSE_CMD logs backend
            exit 1
        fi
        
        print_status "Waiting for Backend API... (attempt $attempt/$max_attempts)"
        sleep 10
        attempt=$((attempt + 1))
    done
    
    # Wait for Frontend
    print_status "Waiting for Frontend..."
    attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        if curl -f http://localhost:3000 >/dev/null 2>&1; then
            print_success "Frontend is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            print_error "Frontend failed to start within expected time"
            $DOCKER_COMPOSE_CMD logs frontend
            exit 1
        fi
        
        print_status "Waiting for Frontend... (attempt $attempt/$max_attempts)"
        sleep 10
        attempt=$((attempt + 1))
    done
}

# Function to check service status
check_services() {
    print_status "Checking service status..."
    
    local services=("postgres" "backend" "frontend")
    local all_healthy=true
    
    for service in "${services[@]}"; do
        if $DOCKER_COMPOSE_CMD ps $service | grep -q "Up"; then
            print_success "$service is running"
        else
            print_error "$service is not running"
            all_healthy=false
        fi
    done
    
    if [ "$all_healthy" = false ]; then
        print_error "Some services failed to start"
        $DOCKER_COMPOSE_CMD logs
        exit 1
    fi
}

# Function to display final information
display_info() {
    local mode=${1:-development}
    
    echo ""
    echo "🎉 Setup completed successfully!"
    echo ""
    echo "📱 Access the application:"
    
    if [ "$mode" = "production" ]; then
        echo "   Frontend: http://localhost:80"
        echo "   Backend API: http://localhost:8000"
    else
        echo "   Frontend: http://localhost:3000"
        echo "   Backend API: http://localhost:8000"
    fi
    
    echo "   API Documentation: http://localhost:8000/docs"
    echo ""
    echo "📋 Next steps:"
    echo "   1. Open the frontend URL in your browser"
    echo "   2. Click 'Seed Data' to populate sample data"
    echo "   3. Start adding users!"
    echo ""
    echo "🛠️  Useful commands:"
    echo "   View logs: $DOCKER_COMPOSE_CMD logs -f"
    echo "   Stop services: $DOCKER_COMPOSE_CMD down"
    echo "   Restart services: $DOCKER_COMPOSE_CMD restart"
    echo "   Update services: $DOCKER_COMPOSE_CMD up --build -d"
    echo ""
    echo "📁 Project files:"
    echo "   Environment config: .env"
    echo "   Docker Compose: docker-compose.yml"
    echo "   Production config: docker-compose.prod.yml"
    echo ""
}

# Function to show help
show_help() {
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Options:"
    echo "  -h, --help          Show this help message"
    echo "  -p, --production    Deploy in production mode"
    echo "  -d, --development   Deploy in development mode (default)"
    echo "  -c, --clean         Clean up existing containers and volumes"
    echo "  -s, --status        Show service status"
    echo ""
    echo "Examples:"
    echo "  $0                  # Setup in development mode"
    echo "  $0 --production     # Setup in production mode"
    echo "  $0 --clean          # Clean up and setup fresh"
    echo ""
}

# Function to clean up
cleanup() {
    print_status "Cleaning up existing containers and volumes..."
    $DOCKER_COMPOSE_CMD down -v --remove-orphans 2>/dev/null || true
    $DOCKER_COMPOSE_CMD -f docker-compose.prod.yml down -v --remove-orphans 2>/dev/null || true
    print_success "Cleanup completed"
}

# Function to show status
show_status() {
    print_status "Service Status:"
    $DOCKER_COMPOSE_CMD ps
    echo ""
    print_status "Recent Logs:"
    $DOCKER_COMPOSE_CMD logs --tail=20
}

# Main script
main() {
    local mode="development"
    local clean=false
    local status=false
    
    # Parse command line arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            -h|--help)
                show_help
                exit 0
                ;;
            -p|--production)
                mode="production"
                shift
                ;;
            -d|--development)
                mode="development"
                shift
                ;;
            -c|--clean)
                clean=true
                shift
                ;;
            -s|--status)
                status=true
                shift
                ;;
            *)
                print_error "Unknown option: $1"
                show_help
                exit 1
                ;;
        esac
    done
    
    echo "🚀 User Provisioning System Setup"
    echo "=================================="
    echo "OS: $(detect_os)"
    echo "Mode: $mode"
    echo ""
    
    # Check prerequisites
    check_docker
    check_docker_compose
    
    # Setup environment
    setup_env
    
    # Handle status check
    if [ "$status" = true ]; then
        show_status
        exit 0
    fi
    
    # Handle cleanup
    if [ "$clean" = true ]; then
        cleanup
    fi
    
    # Stop existing containers
    stop_containers
    
    # Start services
    start_services "$mode"
    
    # Wait for services
    wait_for_services
    
    # Check service status
    check_services
    
    # Display final information
    display_info "$mode"
}

# Run main function with all arguments
main "$@" 