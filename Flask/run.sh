#!/bin/bash

# Flask Weather App - Quick Start Script
# This script provides easy commands to run the weather app

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}"
echo "╔══════════════════════════════════════╗"
echo "║   🌤️  Flask Weather App - Quick Start║"
echo "╚══════════════════════════════════════╝"
echo -e "${NC}"

# Ensure .env file exists
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚠️  .env file not found. Creating from template...${NC}"
    cp .env.example .env
    echo -e "${YELLOW}A default .env has been created. Customize Flask settings if desired.${NC}"
fi

# Run Flask app
echo -e "${GREEN}✅ Starting Flask Weather App...${NC}"
echo -e "${GREEN}📱 Open your browser: http://localhost:5001${NC}"
echo -e "${GREEN}🛑 Press Ctrl+C to stop the server${NC}"
echo ""

python3 app.py
