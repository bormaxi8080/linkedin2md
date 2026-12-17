#!/bin/bash

set -euo pipefail
umask 077
cd "$(dirname "$0")"
mkdir -p workspace/{input,output/resume,backup}
echo "Installing HackMyResume..."
git clone "https://github.com/bormaxi8080/HackMyResume.git"
cd HackMyResume
npm install hackmyresume
cd ..

#echo "Installing jq..."
## MacOS:
#brew install jq
## or Linux:
#sudo apt-get install jq

echo "Done"
