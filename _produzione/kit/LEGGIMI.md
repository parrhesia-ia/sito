# Kit di produzione (dal 22/11/2026)

Lo spazio di lavoro può essere azzerato: qui c'è tutto il necessario per ripartire.

Nuovo video in una cartella /home/claude/<tema>:
- cp kit/make.py kit/tail_main.py kit/carosello_base.py kit/carosello_chiusura.py .
- cp -r fonts .; cp suoni/firma_ParrhesIA.mp3 firma.mp3; cp suoni/tappeto.mp3 .
- mkdir img voce out; img/photos.json = {"nome": {"file": "...", "credit": "..."}}
- .key: chiave ElevenLabs incollata dall'utente a ogni sessione (MAI nel repository).
- head.py con m.SCENES, scene sc_* e m.SC.update; in tail_main.py cambiare OUTNAME.
- Video: cat head.py tail_main.py > make_x.py; python3 make_x.py --dummy --frames 5,20 (prova), poi python3 make_x.py.
- Carosello: cat carosello_base.py slides.py carosello_chiusura.py > carosello_x.py; python3 carosello_x.py.

## Ripristino dopo un azzeramento (aggiornato il 23/12/2026)
- cp kit/comune_head.py /home/claude/comune_head.py; mkdir -p /home/claude/lib; cp kit/gen_articolo.py /home/claude/lib/
- Cartella del video: make.py, tail_main.py, carosello_base.py, chiusura.py (al posto di carosello_chiusura.py), slides_head.txt, fonts/, firma.mp3, tappeto.mp3, img/photos.json, .key (chmod 600).
- head.py inizia con exec(open("/home/claude/comune_head.py").read()); helper: S, wstart, ap, fade, titolo, card, domanda, stamp, credit, kenburns; colori BLUE GREEN GOLD.
- Carosello: cp slides_head.txt slides.py; aggiungere le slide 1-7; cat carosello_base.py slides.py chiusura.py > carosello_x.py.
- Articolo: gen_articolo.foto(...) e genera(...): bozza in _bozze/<slug>.html + scheda _bozze/<slug>.json; poi tools/pubblica.py.
