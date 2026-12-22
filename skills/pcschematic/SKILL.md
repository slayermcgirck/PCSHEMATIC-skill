---
name: pcschematic
description: Lag eller rett PCSCHEMATIC-tegninger (.PRO) for motorstyring, med hovedstrøm, styrestrøm, skapdør, skap og rekkeklemmer.
---
# PCSCHEMATIC: motorstyring

For PCSCHEMATIC Automation. Svar på norsk bokmål. Verktøyene ligger i `scripts/`.
Skillen har ingen mal eller symboler: bruk brukerens egen .PRO-fil som mal.

## Arbeidsgang
1. Les oppgaven og list hva hver tegning skal vise. Spør bare om det som endrer tegningen
   (motorstrøm, spolespenning, ekstra vern, nødstopp via sikkerhetsrelé).
2. Be om en .PRO-fil brukeren har tegnet, og om komponentlisten hvis det finnes en.
   Merking og stil i brukerens filer går foran eksemplene her.
3. Skriv et lite byggeskript med `scripts/pcs.py` (se `scripts/example.py`).
4. Kontroller: `sim.py` på styrestrømmen (start, stopp, holding, nødstopp, forrigling, utløst vern),
   `render.py` på side 7 8 og med `--mec` på 12 13, og se på bildene.
5. Lagre som nye filer. Overskriv bare når brukeren ber om det, og ta kopi først.
   Er filen åpen (`.PROlck` finnes): be brukeren lukke uten å lagre.
6. Si kort hva som er endret og hva som er antatt, og at filene ikke er åpnet i PCSCHEMATIC.

## Sider (eksempel på oppsett)
7 = styrestrøm, 8 = hovedstrøm, 12 = skapdør, 13 = skap og rekkeklemmer.

## Slik ser styrestrømmen ut (side 7)
- Vannrett +24V øverst (y=260000) og 0V nederst (y=60000), fra x=40000 til 380000, med signalsymboler.
- Loddrett kjede til venstre (x=90000), ovenfra og ned:
  overlast 95-96, nødstopp S0 21-22, STOPP 1-2, START 3-4, spole A1-A2.
- Holdekontakt 13-14 i egen gren til høyre (x=115000) over START.
- Flere spoler/tidsrelé: parallelt på samme node, bortover mot høyre.
- Lamper i egne kolonner til høyre (fra x=210000, ca. 30000 mellom): kontakt øverst, lampe på y=207500,
  ned til 0V. Feillampe sist, fra 97-98.
- Forrigling: NC 21-22 fra den andre kontaktoren rett over spolen. Endebryter NC under forriglingen.

```
+24V ──┬──────────────┬────────┬────────┬───
     QF3 95-96      Q1 61-62  Q1 53-54  QF3 97-98
     S0  21-22        │        │        │
     S1  1-2          │        │        │
       ├──────┐       │        │        │
     S1 3-4  Q1 13-14 │        │        │
       ├──────┘       │        │        │
     Q1 A1-A2        P3       P1       P2
0V  ───┴──────────────┴────────┴────────┴───
```

## Hovedstrøm (side 8)
- L1, L2, L3 vannrett øverst (260000/250000/240000). Kolonner x=105000/110000/115000.
- Ovenfra: -QF1, kontaktor, overlastrelé, motor. Motor nr. 2 75000 til høyre.
- Vender: -Q2 ved siden av -Q1, L1 og L3 byttet på utgangen.
- Stjerne-trekant: -Q1 hoved, -Q3 trekant, -Q2 stjerne (kortslutter U2 V2 W2).
- Til høyre: -QF2 (x=320000) og -PS1 (x=345000), ut til +24V og 0V.

## Dør og skap (side 12, 13)
Kopier komponentene fra brukerens mal og flytt dem. Dør: -S0, -S1, -S2 i nederste rad, lamper -P1..-P4 over.
Skap: -QF1, -QF2, -PS1 øverst, kontaktorer med LADC22 i midten med overlast under, -T1,
rekkeklemmer -X1 nederst med tekstliste (nr: motorledning / ledning ut av skapet).

## Frekvensomformer
Bruk symbolet for den aktuelle omformeren. Sjekk i databladet om den har 1-fase eller 3-fase inn,
hvordan motoren skal kobles, og klemmer og parametere for start/stopp.

## Vanlige feil å unngå
- Styrespenningen må passe spoler og lamper (24 V DC-komponenter: +24V/0V, ikke L1/N).
- Tre faser skal til L1, L2 og L3, ikke alle på L1.
- Tidsrelé-spolen parallelt med kontaktorspolen, ikke i serie. Husk holdekontakt.
- Kontroller at ingen holdegren kan gå rett til 0V (kortslutning).
- Riktig Typ/Art på hver komponent etter kopiering (lampefarge, hjelpekontaktblokk, tidsrelé).
- Sjekk at overlastvernets område dekker motorstrømmen.
- Ikke skriv at noe er testet når det ikke er testet fysisk.

## Filformat (.PRO)
Tekst, UTF-8 med BOM, CRLF. Koordinater i 1/1000 mm. `.PageNo`, `.com ... .end`, ledning er
`.polyline 128` med nodenummer; samme node = koblet, kryssende streker kobler ikke.
Symboldefinisjoner (`.PCsCADSymbol`) ligger før første side; mangler de, vises ikke komponenten
(rød rute i render.py).
