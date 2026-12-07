#! /bin/bash

if [ $1 = "--help" ]; then
  echo "Example usage ./copy_util.sh /file/path.txt /location/path"
  exit 0
fi

if  [ ! -f $1 ]; then
  echo "$1 is not a file or does not exist"
  exit 1
fi

if [ ! -d $2 ]; then
  echo "$2 is not a directory or does not exist"
  exit 1
fi

cp "${1}" "${2}"