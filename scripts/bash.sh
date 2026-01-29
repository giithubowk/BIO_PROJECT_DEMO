#!/bin/bash

# Script to copy a file from source to target path

# Check if correct number of arguments provided
if [ $# -ne 2 ]; then
    echo "Usage: $0 <source_path> <target_path>"
    echo "Example: $0 archives/archives.tar.gz archives/archives_copy.tar.gz"
    exit 1
fi

SOURCE=$1
TARGET=$2

# Check if source file exists
if [ ! -f "$SOURCE" ]; then
    echo "Error: Source file '$SOURCE' does not exist."
    exit 1
fi

# Copy the file
cp "$SOURCE" "$TARGET"

if [ $? -eq 0 ]; then
    echo "Success: File copied from '$SOURCE' to '$TARGET'"
    ls -lh "$TARGET"
else
    echo "Error: Failed to copy file"
    exit 1
fi
