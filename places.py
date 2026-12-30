# Each place: lat, lon, then (name, info, how to get there, ticket) per language
PLACES = [
 (49.4106, 8.7153, {
 "ar": ("قلعة هايدلبرج", "مقر أمراء بالاتينات، أول ذكر لها حوالي 1225. دمرها الفرنسيون في 1689 و1693، وأحرقت صاعقة أجزاء منها 1764.", "تلفريك من Kornmarkt أو سلالم حوالي 15 دقيقة.", "11€ حتى 31/12/2026 ثم 12€، شاملة التلفريك."),
 "de": ("Schloss Heidelberg", "Residenz der Kurfürsten von der Pfalz, um 1225 erstmals erwähnt. 1689 und 1693 von französischen Truppen zerstört, 1764 Brand durch Blitzschlag.", "Bergbahn ab Kornmarkt oder ca. 15 Minuten über Treppen.", "11 € bis 31.12.2026, danach 12 €, inkl. Bergbahn."),
 "en": ("Heidelberg Castle", "Seat of the Electors Palatine, first mentioned around 1225. Wrecked by French troops in 1689 and 1693, then burned by lightning in 1764.", "Funicular from Kornmarkt, or about 15 minutes up the steps.", "€11 until 31 Dec 2026, then €12, funicular included.")}),
 (49.4138, 8.7098, {
 "ar": ("الكوبري القديم", "كوبري حجري بُني 1786–1788 في عهد كارل تيودور. نُسف جزء منه 1945 وأعيد بناؤه.", "3 دقائق مشي من Marktplatz.", "مجاني"),
 "de": ("Alte Brücke", "Steinbrücke von 1786–1788 unter Karl Theodor. 1945 teilweise gesprengt und wieder aufgebaut.", "3 Minuten zu Fuß vom Marktplatz.", "Kostenlos"),
 "en": ("Old Bridge", "Stone bridge built 1786–1788 under Karl Theodor. Partly blown up in 1945 and rebuilt.", "3 minutes on foot from Marktplatz.", "Free")}),
 (49.4122, 8.7098, {
 "ar": ("كنيسة الروح القدس", "بُنيت من حوالي 1400 إلى أوائل القرن 16. ضمت المكتبة البالاتينية التي نُقلت إلى روما 1623.", "في وسط Marktplatz.", "الكنيسة مجانية عادةً، والبرج برسوم."),
 "de": ("Heiliggeistkirche", "Erbaut von etwa 1400 bis ins frühe 16. Jahrhundert. Die Bibliotheca Palatina kam 1623 nach Rom.", "Mitten auf dem Marktplatz.", "Kirche meist kostenlos, Turm gegen Gebühr."),
 "en": ("Church of the Holy Spirit", "Built from about 1400 into the early 1500s. Its Palatine Library was taken to Rome in 1623.", "In the middle of Marktplatz.", "Church usually free, fee for the tower.")}),
 (49.4117, 8.7091, {
 "ar": ("بيت الفارس", "بناه تاجر القماش Charles Bélier سنة 1592، ونجا من حريق 1693.", "أمام كنيسة الروح القدس.", "الفرجة من الخارج مجانية"),
 "de": ("Haus zum Ritter", "1592 vom Tuchhändler Charles Bélier erbaut, überstand den Stadtbrand von 1693.", "Gegenüber der Heiliggeistkirche.", "Außenansicht kostenlos"),
 "en": ("Knight's House", "Built in 1592 by cloth merchant Charles Bélier; it survived the fire of 1693.", "Opposite the Church of the Holy Spirit.", "Free to view outside")}),
 (49.4104, 8.7064, {
 "ar": ("الجامعة القديمة وسجن الطلبة", "الجامعة تأسست 1386، والمبنى 1712–1728. سجن الطلبة استُخدم حتى 1914.", "5 دقائق مشي من Marktplatz.", "تقريباً 7.50€ (مصدر غير رسمي). السجن مغلق حتى 11/1/2027."),
 "de": ("Alte Universität und Studentenkarzer", "Universität gegründet 1386, Gebäude von 1712–1728. Der Karzer wurde bis 1914 genutzt.", "5 Minuten zu Fuß vom Marktplatz.", "Ca. 7,50 € (inoffizielle Quelle). Karzer bis 11.01.2027 geschlossen."),
 "en": ("Old University and Student Prison", "University founded in 1386, building from 1712–1728. The student prison was used until 1914.", "5 minutes on foot from Marktplatz.", "About €7.50 (unofficial source). Prison closed until 11 Jan 2027.")}),
 (49.4098, 8.7080, {
 "ar": ("الكنيسة اليسوعية", "كنيسة باروكية بُنيت 1712–1759، وبرجها 1868–1872.", "3 دقائق من الجامعة القديمة.", "مجاني"),
 "de": ("Jesuitenkirche", "Barockkirche von 1712–1759, Turm von 1868–1872.", "3 Minuten von der Alten Universität.", "Kostenlos"),
 "en": ("Jesuit Church", "Baroque church built 1712–1759, tower added 1868–1872.", "3 minutes from the Old University.", "Free")}),
 (49.4117, 8.7046, {
 "ar": ("متحف بالاتينات", "في قصر من 1712، وأساس مجموعته جمعها Charles de Graimberg.", "Hauptstraße 97.", "راجع موقع المتحف"),
 "de": ("Kurpfälzisches Museum", "In einem Palais von 1712; Grundstock ist die Sammlung Charles de Graimbergs.", "Hauptstraße 97.", "Siehe Website des Museums"),
 "en": ("Palatinate Museum", "Housed in a 1712 palace; based on Charles de Graimberg's collection.", "Hauptstraße 97.", "Check the museum website")}),
 (49.4160, 8.6990, {
 "ar": ("ممشى الفلاسفة", "طريق بإطلالة على القلعة، كان يتمشى فيه أساتذة وطلبة الجامعة.", "من الكوبري القديم عبر Schlangenweg، طلوع حوالي 20 دقيقة.", "مجاني"),
 "de": ("Philosophenweg", "Höhenweg mit Schlossblick, beliebt bei Professoren und Studenten.", "Von der Alten Brücke über den Schlangenweg, ca. 20 Minuten bergauf.", "Kostenlos"),
 "en": ("Philosophers' Walk", "Hillside path facing the castle, favoured by professors and students.", "From the Old Bridge up Schlangenweg, about 20 minutes uphill.", "Free")}),
 (49.4240, 8.7060, {
 "ar": ("دير سانت ميخائيل والمدرج", "أطلال دير من القرن 11، ومدرج بناه النازيون 1934–1935 للدعاية.", "45–60 دقيقة مشي من ممشى الفلاسفة.", "مجاني"),
 "de": ("Michaelskloster und Thingstätte", "Klosterruine aus dem 11. Jahrhundert; Thingstätte von 1934–1935 für NS-Propaganda.", "45–60 Minuten zu Fuß vom Philosophenweg.", "Kostenlos"),
 "en": ("St Michael's Monastery and Thingstätte", "11th-century monastery ruins; amphitheatre built 1934–1935 for Nazi propaganda.", "45–60 minutes on foot from the Philosophers' Walk.", "Free")}),
 (49.4039, 8.7255, {
 "ar": ("قمة Königstuhl", "تلفريك تاريخي، خطه العلوي من 1907، وإطلالة على وادي النيكر.", "من Kornmarkt مع تغيير في Molkenkur.", "تذكرة منفصلة، راجع موقع Bergbahn"),
 "de": ("Königstuhl", "Historische Bergbahn (oberer Abschnitt von 1907) mit Blick ins Neckartal.", "Ab Kornmarkt, Umstieg an der Molkenkur.", "Eigenes Ticket, siehe Bergbahn-Website"),
 "en": ("Königstuhl summit", "Historic funicular (upper section from 1907) with views over the Neckar valley.", "From Kornmarkt, change at Molkenkur.", "Separate ticket, see the Bergbahn website")}),
]
