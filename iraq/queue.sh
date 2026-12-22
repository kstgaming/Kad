#!/bin/bash
# wait for any running build, then render the given scenes
cd "$(dirname "$0")"; while pgrep -f "bash ./build.sh" >/dev/null; do sleep 5; done; exec ./build.sh "$@"
