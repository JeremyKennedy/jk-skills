#!/usr/bin/env bash
# Re-vendor the upstream Impeccable skill snapshot.
#
# The official installer is the only thing that knows the skill's current
# layout, so run it into a throwaway project and copy the skill directory it
# produces. Upstream hooks and provider agents are deliberately excluded:
# Agent Hub owns delivery, and the skill works without the hooks.
set -euo pipefail

root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
dest="${root}/adopted-skills/impeccable"
tmp=$(mktemp -d)
stage=$(mktemp -d "${dest}.stage.XXXXXX")
backup="${dest}.backup.$$"
cleanup() {
    rm -rf "${tmp}" "${stage}"
    if [ -d "${backup}" ] && [ ! -e "${dest}" ]; then
        mv "${backup}" "${dest}"
    fi
}
trap cleanup EXIT

# Keep the snapshot's installer version reproducible; update this pin together
# with an intentional vendor refresh.
PINNED_VERSION=4.9.1

cd "${tmp}"
npx --yes "impeccable@${PINNED_VERSION}" install --scope=project --providers=claude --no-hooks -y

src="${tmp}/.claude/skills/impeccable"
test -f "${src}/SKILL.md" || { echo "installer produced no SKILL.md" >&2; exit 1; }

version=$(sed -n 's/^version: *//p' "${src}/SKILL.md" | head -1)
test -n "${version}" || { echo "installed skill has no version" >&2; exit 1; }
test "${version}" = "${PINNED_VERSION}" || {
    echo "installer returned ${version}, expected pinned ${PINNED_VERSION}" >&2
    exit 1
}
test -d "${src}/reference" || { echo "installer produced no reference directory" >&2; exit 1; }
test -d "${src}/scripts" || { echo "installer produced no scripts directory" >&2; exit 1; }

cp "${src}/SKILL.md" "${stage}/SKILL.md"
cp -R "${src}/reference" "${stage}/reference"
cp -R "${src}/scripts" "${stage}/scripts"
if [ -f "${src}/LICENSE" ]; then
    cp "${src}/LICENSE" "${stage}/LICENSE"
else
    curl -fsS https://www.apache.org/licenses/LICENSE-2.0.txt -o "${stage}/LICENSE"
fi

mv "${dest}" "${backup}"
mv "${stage}" "${dest}"
rm -rf "${backup}"

sed -i.bak "/^## Impeccable$/,/^## / s/^Revision: .*/Revision: ${version}/" "${root}/ATTRIBUTION.md"
rm -f "${root}/ATTRIBUTION.md.bak"

echo "vendored impeccable ${version} into ${dest}"
echo "review the diff, then run: just check"
