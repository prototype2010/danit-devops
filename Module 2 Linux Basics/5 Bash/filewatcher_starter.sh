#!/bin/bash

mkdir -p /home/boris/watch
stdbuf -oL /usr/bin/fswatch -x --event Created /home/boris/watch | while IFS= read -r line; do
  case "$line" in
    *IsFile*|*Created*)
      echo "File created: $line"
      ;;
  esac
done