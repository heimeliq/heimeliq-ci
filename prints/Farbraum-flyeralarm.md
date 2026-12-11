Farbraum
- Profil: Die Checkliste von Flyeralarm nennt ISO Coated v2 300 % (ECI) auf Basis von FOGRA39, eingebunden als Output-Intent, und als Format PDF/X-3. Danach
  habe ich das PDF gebaut.
- Welche Profildatei: Die ECI-Version konnte ich nicht direkt herunterladen. Ich habe deshalb ISO Coated v2 300 % von basICColor verwendet. Es gilt für
  dieselbe Druckbedingung (FOGRA39, maximal 300 %) und darfwerden. Im PDF ist es als Output-Intent FOGRA39 eingebettet.
- Inhalt: Im PDF steckt kein RGB mehr. Der höchste Farbauftrag liegt bei etwa 300 %, entspricht also dem Profil.
- Bilder: Die Fotos sind als CMYK-JPEG mit 306 bzw. 345 ppi

Quellen:
- Flyeralarm Checkliste Druckdatenerstellung (https://www.flyeralarm.com/blog/wp-content/uploads/Flyeralarm_Checkliste_Druckdatenerstellung-1.pdf)
- Flyeralarm-Blog zu PDF/X (https://flyeralarm.com/blog/en?p=24986)
- ECI Downloads (https://eci.org/doku.php_id=en:downloads.html)
- ISOcoated_v2_300_bas.icc (Apache FOP) (https://apache.googlesource.com/xmlgraphics-fop/+/refs/tags/fop-2_1/test/resources/color/ISOcoated_v2_300_bas.icc)
- OpenICC Profile Packages (https://wiki.freedesktop.org/www/OpenIcc/ProfilePackages/)