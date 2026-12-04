UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
cd vapx/out
curl -sL -m 40 -A "$UA" -D h.txt -o index.html https://www.vap.org.tr/ ; echo "kod: $?"; head -20 h.txt; wc -c index.html
grep -oE '(src|href)="[^"]+\.(js|json)[^"]*"' index.html | sort -u | head -80
grep -oE 'https?://[a-zA-Z0-9./_-]*(api|Api|service|data)[a-zA-Z0-9./_?=&-]*' index.html | sort -u | head -60
grep -oE '<a [^>]*href="[^"]+"' index.html | grep -oE 'href="[^"]+"' | sort -u | head -150
