if [ ! "$@" ]; then
  echo "Fruits not provided"
  exit 1
fi

for word in "$@";
do
  echo "$word"
done