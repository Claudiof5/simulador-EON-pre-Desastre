#!/bin/sh
# Exporta ../TCC_apresentacao.pptx para ../TCC_apresentacao_preview.pdf pelo Keynote (macOS).
set -e
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
PPTX="$RAIZ/TCC_apresentacao.pptx"
PDF="$RAIZ/TCC_apresentacao_preview.pdf"
rm -f "$PDF"
osascript <<APPLESCRIPT
tell application "Keynote"
  set doc to open POSIX file "$PPTX"
  delay 2
  export doc to POSIX file "$PDF" as PDF
  close doc saving no
end tell
APPLESCRIPT
echo "written $PDF"
