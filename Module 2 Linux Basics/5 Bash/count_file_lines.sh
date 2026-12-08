#! /bin/bash

if [ ! $1 ]; then
  echo "Filename not provided"
  exit 1
fi

if [ ! -f  $1 ]; then
  echo "File ${1} not found"
  exit 1
fi

wc -l $1