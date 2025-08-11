#!/bin/bash

# Remove the existing hummingbot image if it exists
docker image rm hummingbot/hummingbot:latest || true

(cd .deps/hummingbot && docker build . )
(cd .deps/hummingbot && docker build -t hummingbot/hummingbot:latest .)

# Creating .env file with the required environment variables
echo "CONFIG_PASSWORD=a" > .env
echo "BOTS_PATH=$(pwd)" >> .env
echo "CONTROLLERS_PATH=$(pwd)/.deps/hummingbot/controllers" >> .env

# Running docker-compose in detached mode
docker compose -f docker-compose-local.yml up -d --no-deps --build
