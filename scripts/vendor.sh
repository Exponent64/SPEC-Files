#!/usr/bin/bash

set -euo pipefail

NAME="${1}"
SPEC="${NAME}.spec"

WORK_DIR="${PWD}/${NAME}"
TARGET_DIR="${PWD}/target"
COMMIT="$(awk '$1 == "%global" && $2 == "release_commit" {print $3}' "${WORK_DIR}/${SPEC}")"

EXTRACT_DIR="${WORK_DIR}/${NAME}-${COMMIT}"
CARGO_DIR="$(mktemp -d)"

trap 'rm -rf -- "${EXTRACT_DIR}" "${CARGO_DIR}"' EXIT

mkdir -p -- "${TARGET_DIR}"

(
    cd -- "${WORK_DIR}"
    spectool --get-files "${SPEC}"
    sha512sum --check --ignore-missing checksums.txt
)

tar -xzf "${WORK_DIR}/${COMMIT}.tar.gz" -C "${WORK_DIR}"

(
    cd -- "${EXTRACT_DIR}"
    CARGO_HOME="${CARGO_DIR}" cargo vendor --versioned-dirs --locked vendor > "${TARGET_DIR}/vendor.toml"

    tar --sort=name \
    --format=posix \
    --pax-option='exthdr.name=%d/PaxHeaders/%f,delete=atime,delete=ctime' \
    --clamp-mtime --mtime="1970-01-01 00:00:00Z" \
    --numeric-owner \
    --owner=0 --group=0 \
    --mode='go+u,go-w' \
    -Jcf "${TARGET_DIR}/${NAME}-vendor.tar.xz" vendor/
)
