#!/bin/bash
set +e

# pytest is baked into the environment image (environment/Dockerfile).
pytest /tests/test_outputs.py -rA --ctrf=/tests/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /tests/reward.txt
else
  echo 0 > /tests/reward.txt
fi

exit "$status"
