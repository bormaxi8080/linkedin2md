#!/bin/bash
#https://github.com/bormaxi8080/linkedin2md.git

#bash build.sh "/Volumes/Transcend/projects/linkedin2md/input"
# "/Volumes/Transcend/projects/linkedin2md/output"
# "/Volumes/Transcend/projects/linkedin2md/backup"
# 1

if [ ${#@} -lt 3 ]; then
    echo "usage: $0 [SOURCE PATH] [DESTINATION PATH] [BACKUP_PATH]"
    exit 1;
fi

set -euo pipefail
umask 077
ROOT="$(cd "$(dirname "$0")" && pwd)"
SOURCE_PATH="$(cd "${1:?Missing source}" && pwd -P)"
DESTINATION_PATH="$(cd "${2:?Missing destination}" && pwd -P)"
BACKUP_PATH="$(cd "${3:?Missing backup}" && pwd -P)"
for first in "$SOURCE_PATH" "$DESTINATION_PATH" "$BACKUP_PATH"; do
  [[ "$first" != / ]] || exit 1
done
[[ "$SOURCE_PATH" != "$DESTINATION_PATH" && "$SOURCE_PATH" != "$BACKUP_PATH" && "$BACKUP_PATH" != "$DESTINATION_PATH" ]] || exit 1
mkdir -p "$DESTINATION_PATH/resume"

REGENERATE=0
if [ "${4:-}" ]
then
  if [ "$4" == 1 ]
  then
    REGENERATE=1
  else
    REGENERATE=0
  fi
fi

# temp path
RUN_DIR="$(mktemp -d)"
trap 'rm -rf -- "$RUN_DIR"' EXIT

# remember current path
CURRENT_PATH="$PWD"

echo "This is script for build candidates resume parsed from LinkedIn and other resources in JSON format."
echo "See README documentation for more information."
echo "Source folder: $SOURCE_PATH"
echo "Destination folder: $DESTINATION_PATH"
echo "Backup folder: $BACKUP_PATH"
echo ""

echo "Start resume building..."
echo ""

# files counter
COUNTER=0;

# markdown separator
SEPARATOR="----"

# summary profile text
PROFILE_TEXT=""

# JSON processing
for file in "$SOURCE_PATH"/*; do
  [[ -f "$file" && ! -L "$file" ]] || continue
  TMP="$(mktemp -d "$RUN_DIR/profile.XXXXXXXX")"
  # shellcheck disable=SC2006
  base_name=`basename "$file"`
  echo "Processing file: $base_name"

  # file extension
  extension="${file##*.}"
  # profile name
  profile_name="${base_name%.*}"

  # JSON
  if [ "$extension" = "json" ]
  then
    # shellcheck disable=SC2001
    profile_name="${profile_name%.resume}"
  fi

  [[ -n "$profile_name" && "$profile_name" != .* ]] || exit 1
  # mk profile directory if not exists
  DIR=$DESTINATION_PATH"/resume/"$profile_name
  if [ ! -d "$DIR" ]; then
      # make profile directory if not exists
      mkdir "$DIR"
      mkdir "$DIR/artifacts"
  fi

  # JSON
  if [ "$extension" = "json" ]
  then
    ## TODO: check INVALID resume verification parameters

    # validate resume
    node "$ROOT/HackMyResume/src/cli/index.js" validate "$file" -d
    # analyze resume
    node "$ROOT/HackMyResume/src/cli/index.js" analyze "$file" --debug

    # build resumes in such formats
    #node "$ROOT/HackMyResume/src/cli/index.js" build "$file" TO "$TMP"/"${profile_name}".all
    node "$ROOT/HackMyResume/src/cli/index.js" build "$file" TO "$TMP"/"${profile_name}".md \
    "$TMP"/"${profile_name}".pdf -d

    [[ -s "$TMP/$profile_name.md" && -s "$TMP/$profile_name.pdf" ]]
    cp "$file" "$BACKUP_PATH/"
    cp "$file" "$TMP/$profile_name.md" "$TMP/$profile_name.pdf" "$DIR/"

    # write special profile summary file if it NOT exists only
    # as concept this is a minimalist script and data storage without profile exists and other checking
    if [ "$REGENERATE" == 1 ] || [[ "$REGENERATE" == 0 && ! -f "$DIR"/"$profile_name.summary.md" ]]; then
      # generate uniq profile id
      uuid=$(uuidgen)
      #echo "$uuid"

      profile=$(<"$DIR"/"$profile_name.resume.json")

      basics=$(echo "$profile" | jq ".basics")
        name=$(echo "$basics" | jq ".name")
        label=$(echo "$basics" | jq ".label")
        email=$(echo "$basics" | jq ".email")
        phone=$(echo "$basics" | jq ".phone")
        url=$(echo "$basics" | jq ".url")
        summary=$(echo "$basics" | jq ".summary")
        location=$(echo "$basics" | jq ".location")
          country_code=$(echo "$location" | jq ".countryCode")
        profiles=$(echo "$basics" | jq ".profiles")
          profiles_url=$(echo "$profiles" | jq -r ".[0,1].url")
          profiles_url_origin=$profiles_url
          if [ "$profiles_url" != "" ]
          then
            profiles_url="$profiles_url\n"
          fi

          ## TODO: remove null values

          #profiles_url=$(sed -e 's/null//g')
          #echo "$profiles_url"

        #echo "$profiles_url"
        #echo "${#$profiles_url}"
        #length=$(echo -n "$profiles_url" | wc -m)
        #echo "$length"

        # Check profile photo exists
        profile_photo_exists=0
        PHOTO_FILE="$DIR/$profile_name.jpeg"
        if test -f "$PHOTO_FILE"; then
          profile_photo_exists=1
        else
          PHOTO_FILE="$SOURCE_PATH/$profile_name.jpeg"
          if test -f "$PHOTO_FILE"; then
            profile_photo_exists=1
          fi
        fi

        profile_photo=""
        if [ $profile_photo_exists = 1 ]
        then
          profile_photo="![alt text]($profile_name.jpeg "$profile_name")"
        fi

        name="${name%\"}"
        name="${name#\"}"

        label="${label%\"}"
        label="${label#\"}"
        label_origin=$label
        if [[ -n "$label" && "$label" != null ]]
        then
          label="$label\n"
        fi

        email="${email%\"}"
        email="${email#\"}"
        if [[ -n "$email" && "$email" != null ]]
        then
          email="Email: <a href='mailto:$email'>$email</a>  "
        fi

        phone="${phone%\"}"
        phone="${phone#\"}"
        if [[ -n "$phone" && "$phone" != null ]]
        then
          phone="Phone: $phone"
        fi

        url="${url%\"}"
        url="${url#\"}"
        if [[ -n "$url" && "$url" != null ]]
        then
          url="Url: $url\n"
        fi

        summary="${summary%\"}"
        summary="${summary#\"}"
        if [[ -n "$summary" && "$summary" != null ]]
        then
          summary="$summary\n"
        fi

        country_code="${country_code%\"}"
        country_code="${country_code#\"}"

      PROFILE_TEXT="# $name\n
Profile ID: $uuid
Country code: $country_code
Resume Links: [MD]($profile_name.md)  [VCF]($profile_name.vcf)  [PDF]($profile_name.pdf)  [PDF original]($profile_name.original.pdf)  [JSON]($profile_name.resume.json)\n
$label
$profile_photo
Profiles:
$profiles_url
$email
$phone
$url
Summary:
$summary
### Additional information:\n$SEPARATOR\n
Place additional profile information here!\n\n$SEPARATOR
### Links:
[Contacts in VCF]($profile_name.vcf)
[Resume in Markdown]($profile_name.md)
[Original PDF]($profile_name.original.pdf)
[Generated PDF]($profile_name.pdf)
[Source JSON]($profile_name.resume.json)\n
[Profiles List](/profiles.md)"
      echo -e "$PROFILE_TEXT" > "$DIR"/"$profile_name.summary.md"

      dt=$(date +"%d.%m.%Y")

      PROFILE_TEXT="### $name
[Summary]($profile_name/$profile_name.summary.md)  [MD]($profile_name/$profile_name.md)  [VCF]($profile_name/$profile_name.vcf)  [PDF]($profile_name/$profile_name.pdf)  [PDF original]($profile_name/$profile_name.original.pdf)  [JSON]($profile_name/$profile_name.resume.json)

$dt $country_code
$email
$phone
$profiles_url_origin

$label_origin

----
"
     echo "$PROFILE_TEXT" >> "$DESTINATION_PATH"/"profiles.md"

    fi
  fi

  # PDF (original)
  if [ "$extension" = "pdf" ]
  then
    cp "$file" "$DIR"/"$profile_name.original.$extension"
    cp "$file" "$BACKUP_PATH"/"$profile_name.original.$extension"

  fi

  # VCF
  if [ "$extension" = "vcf" ]
  then
    cp "$file" "$BACKUP_PATH"
    cp "$file" "$DIR/"
  fi

  # JPEG
  if [ "$extension" = "jpeg" ]
  then
    cp "$file" "$BACKUP_PATH"
    cp "$file" "$DIR/"
  fi

  # shellcheck disable=SC2219
  ((COUNTER+=1));
  echo ""
done

echo "Processed $COUNTER files"
echo "Done"
