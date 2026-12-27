#!/bin/bash
# Rebuild page, PWA, APK and push. Usage: deploy.sh VERSIONCODE "message"
set -e
W=/home/user/work; A=~/apk; R=/home/user/fiches-de-commande; P=/mnt/project-files/app-fiches-commande
D="/mnt/project-files/Moved chats/Projet de commande et inventaire-e9aeb4cb"
cd $W && python3 build_page.py src page.html
python3 - <<'PY'
s=open('/home/user/work/page.html').read()
p=s.replace('<title>Outil Antiquaires</title>','<title>Outil Antiquaires</title>\n<link rel="manifest" href="manifest.json"><meta name="theme-color" content="#2F2F2F"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png">',1)
i=p.rfind('</body></html>');p=p[:i]+"<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js')</script>\n"+p[i:]
open('/home/user/work/pwa/index.html','w').write(p)
import os
open(os.path.expanduser('~/apk/assets/index.html'),'w').write(s.replace('<title>Outil Antiquaires</title>','<title>Outil Antiquaires</title>\n<meta name="theme-color" content="#2F2F2F">',1))
PY
V=$1; sed -i -E "s/android:versionCode=\"[0-9]+\" android:versionName=\"[^\"]+\"/android:versionCode=\"$V\" android:versionName=\"1.$V\"/" $A/AndroidManifest.xml
OLD=$(grep -o "fiches-v[0-9]*" $W/pwa/sw.js); sed -i "s/$OLD/fiches-v$((${OLD#fiches-v}+1))/" $W/pwa/sw.js
BT=~/android/sdk/build-tools/34.0.0; PJ=~/android/sdk/platforms/android-34/android.jar; cd $A
rm -rf out/classes && mkdir -p out/classes && javac -source 8 -target 8 -nowarn -bootclasspath $PJ -cp $PJ -d out/classes src/fr/fiches/commande/*.java 2>&1 | grep -iE "error" || true
$BT/d8 --min-api 29 --lib $PJ --output out/ $(find out/classes -name '*.class') 2>&1 | grep -v Picked || true
$BT/aapt2 compile --dir res -o out/res.zip
$BT/aapt2 link -o out/base.apk -I $PJ --manifest AndroidManifest.xml -A assets out/res.zip
cp out/base.apk out/u.apk && (cd out && zip -q u.apk classes.dex) && $BT/zipalign -f 4 out/u.apk out/a.apk
$BT/apksigner sign --ks out/k.jks --ks-pass pass:fiches123 --out out/FichesDeCommande.apk out/a.apk 2>&1 | grep -v Picked || true
$BT/apksigner verify out/FichesDeCommande.apk 2>&1 | grep -v Picked || true
cp out/FichesDeCommande.apk /mnt/project-files/FichesDeCommande.apk; cp AndroidManifest.xml $P/android-source/
cp $W/pwa/* $P/; rm -f /mnt/project-files/app-fiches-commande.zip; zip -qj /mnt/project-files/app-fiches-commande.zip $W/pwa/*
cp $W/build_page.py $W/build_print.py $W/src/data.py $W/deploy.sh "$D/"
cp $W/pwa/* $R/; cp out/FichesDeCommande.apk $R/; cp $W/build_page.py $W/build_print.py $W/src/data.py $W/deploy.sh $R/source/; mkdir -p $R/source/logos; cp $W/src/logos/* $R/source/logos/; cp $W/src/inv.html $W/src/inv.js $W/src/sync.js $W/src/inventaire.json $R/source/; cp $W/src/inv.html $W/src/inv.js $W/src/sync.js $W/src/inventaire.json "$D/"; cp AndroidManifest.xml $R/source/android/; mkdir -p $R/source/android/java $R/source/android/assets; cp src/fr/fiches/commande/*.java $R/source/android/java/; cp assets/migrate.html $R/source/android/assets/
cd $R && git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "$2

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01E9okCxwFz2aLMsmoYzFR4b" && git -c push.negotiate=true push -q 2>&1 | tail -1
echo deployed
