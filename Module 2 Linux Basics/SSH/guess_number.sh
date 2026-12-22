#!/bin/bash

random=`shuf -i 1-100 -n 1`
echo "random is $random"

for _ in {1..5}; do
  echo "Enter your number"
  read user_input

  if [ "$user_input" -eq "$random" ]; then
    echo 'You won'
    exit 0
  elif [ "$user_input" -gt "$random" ]; then
    echo 'Its less'
  else
    echo 'Its greater'
  fi
done

echo "Out of attempts"
exit 1
