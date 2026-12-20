# Språkkompassen

Engelska och svenska i skolan. En version av sajten, med menyer och instruktioner på svenska. Startsidan har två val: **Svenska** (`svenska.html`) och **Engelska** (`engelska.html`). Alla länkar är relativa, så sajten fungerar oavsett adress.

- **Övningar på svenska** (`svenska-ovningar.html`) – läsförståelse, hörförståelse, bygg meningar (dra och släpp) och Säg det med ord. Innehåll i `_kalla/sv_ovn.py`. Egna inspelningar av hörtexterna: `ljud/text-<id>-sv.m4a`.
- Min inspelning är pausad tills vidare (koden finns kvar i `_kalla/svenska.py`).

- **Ordbanken** – engelska ord med 🇺🇸 amerikanskt och 🇬🇧 brittiskt uttal, inspelat av lärare.
- **Övningar** – bild och ord, svenska till engelska, US eller UK?, lyssna och välj.
- **Min röst** – skriv, så läser datorn upp med svensk talsyntes. Egna snabbfraser sparas bara i webbläsaren.

## Bygga
Allt innehåll finns i `_kalla/innehall.py`. Kör `python3 _kalla/bygg.py`.

## Lägga in inspelningar
Lägg filerna i `ljud/` som `<id>-us.m4a` och `<id>-uk.m4a` (id står i `innehall.py` och på sidan För lärare), och bygg om.
En knapp utan fil visas grå ("Inspelning kommer").

Publiceras med GitHub Pages från grenen `main`.
