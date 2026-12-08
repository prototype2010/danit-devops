#! /bin/bash

read -ra parts <<< $1

result=''

for (( i=${#parts[@]} -1; i >= 0; i--)); do
  result="$result ${parts[i]}"
done

echo $result