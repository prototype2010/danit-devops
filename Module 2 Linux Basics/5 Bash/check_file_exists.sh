#! /bin/bash
echo "Enter filename:"
read -r file_name

if [ -e "${file_name}" ]; then
  echo "Exists"
else
  echo "Does not exists"
fi;
