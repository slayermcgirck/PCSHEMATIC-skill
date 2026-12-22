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

## Slik installerer du skillen

### Enklest: la Claude gjøre det

Kopier teksten under (kopiknappen øverst til høyre i boksen) og send den til Claude:

```text
Hjelp meg å installere skillen fra https://github.com/slayermcgirck/PCSHEMATIC-skill

1. Hent repoet og les alle filene i skills/pcschematic. Forklar kort hva skriptene gjør,
   og si fra hvis noe ser utrygt ut.
2. Pakk hele mappen pcschematic som pcschematic.skill (en ZIP med selve mappen øverst),
   uten å endre innholdet, og send meg filen.
3. Forklar hvordan jeg lagrer den som skill.

Får du ikke hentet repoet, si fra, så laster jeg opp ZIP-filen i stedet.
```

Trykk deretter på lagre som skill på filkortet du får tilbake. Valget avhenger av appen og
innstillingene dine. Mangler det, kan du laste opp filen manuelt som forklart under.

### Claude (nett- eller skrivebordsappen)

1. Trykk **Code → Download ZIP** øverst på denne siden, og pakk ut filen.
2. Gå inn i `skills/`. Høyreklikk på mappen `pcschematic` og lag en ZIP av den
   (Windows: **Komprimer til ZIP-fil**). ZIP-filen skal inneholde selve mappen, ikke bare filene i den.
3. Slå på kjøring av kode og filoppretting i innstillingene til Claude, hvis det ikke allerede er på.
4. Gå til **Customize → Skills**, trykk **+**, velg **Create skill** og så **Upload a skill**.
   Ser du **Plugins** i sidemenyen i stedet: trykk **Plugins → Add → Upload plugin**.
5. Last opp `pcschematic.zip` og sjekk at skillen er slått på.

### Claude Code

Kopier mappen `skills/pcschematic` til `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`),
og start Claude Code på nytt.

### Første gang du bruker den

1. Start en ny samtale.
2. Legg ved en `.PRO`-fil du har tegnet selv (brukes som mal) og oppgaveteksten.
3. Skriv for eksempel: *«/pcschematic lag en vender med forrigling og endebrytere»*.
4. Åpne filen du får tilbake i PCSCHEMATIC og kontroller den.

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
