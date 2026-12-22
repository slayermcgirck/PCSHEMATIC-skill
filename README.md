# PCSHEMATIC-skill

En skill for [Claude](https://claude.ai) som lager og retter tegninger i PCSCHEMATIC Automation (`.PRO`) for motorstyring.

## Hva den gjør

- Tegner styrestrøm, hovedstrøm, skapdør, skap og rekkeklemmer
- Kan DOL, vender og stjerne-trekant, med holdekontakt, forrigling, endebrytere og tidsrelé
- Sjekker styrestrømmen med en enkel logikksimulering (start, stopp, holding, kortslutning)
- Lager en grov forhåndsvisning av sidene som PNG
- Har en sjekkliste over vanlige feil, som feil styrespenning eller holdegren som kortslutter

## Innhold

| Fil | Hva |
| --- | --- |
| `skills/pcschematic/SKILL.md` | Instruksene Claude følger: arbeidsgang, oppsett og vanlige feil |
| `skills/pcschematic/scripts/pcs.py` | Leser, bygger og lagrer `.PRO`-filer |
| `skills/pcschematic/scripts/sim.py` | Logikksimulering av styrestrømmen på side 7 |
| `skills/pcschematic/scripts/render.py` | Forhåndsvisning som PNG (krever Pillow) |
| `skills/pcschematic/scripts/example.py` | Minste eksempel: start/stopp med holdekontakt |

## Slik bruker du den

1. Last ned repoet (**Code → Download ZIP**).
2. Claude-appen: pakk mappen `skills/pcschematic` som egen ZIP og last den opp som skill.
   Claude Code: kopier mappen til `~/.claude/skills/`.
3. Legg ved en `.PRO`-fil du har tegnet selv (brukes som mal), sammen med oppgaveteksten.
4. Skriv for eksempel: *«/pcschematic lag en vender med forrigling og endebrytere»*.

Skriptene kan også kjøres alene, fra `skills/pcschematic/`:

```
python3 scripts/example.py min_mal.PRO
python3 scripts/sim.py example.PRO "" "S1start" "" "S1stop"
python3 scripts/render.py example.PRO 7
```

## Begrensninger

- Repoet inneholder ingen mal eller symboler, så du må ha din egen `.PRO`-fil.
- Skriptene forutsetter et bestemt sideoppsett (7 = styrestrøm, 8 = hovedstrøm, 12 = skapdør, 13 = skap).
- Filformatet er tolket ved å lese filene, ikke ut fra offisiell dokumentasjon.
- Simuleringen og forhåndsvisningen er forenklede og erstatter ikke fysisk testing.
- Åpne og kontroller alltid resultatet i PCSCHEMATIC, og la en fagperson kontrollere før noe kobles.

Ikke tilknyttet PCSCHEMATIC A/S.
