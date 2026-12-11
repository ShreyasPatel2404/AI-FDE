#!/usr/bin/env bash 
TIME=$(date)
CURRENT_USER=$(whoami)

cd /home/ubuntu/test-folder || exit

mkdir -p scripts logs

cat /dev/null > hello.java

echo "Setup Complete, User info : $CURRENT_USER, Time : $TIME"
