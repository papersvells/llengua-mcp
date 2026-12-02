<p align="center">
  <img src="llengua-mcp-logo.png" alt="Logo de Llengua MCP" width="300">
</p>

# Llengua-mcp: assessorament de llengua catalana amb fonts verificades per al teu assistent

[![CI](https://github.com/papersvells/llengua-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/papersvells/llengua-mcp/actions/workflows/ci.yml)

**Llengua** és un servidor local de [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
que connecta assistents d'IA amb diccionaris, gramàtiques i corpus de català.
Pregunta-li per una paraula, una expressió o una frase i demana-li que consulti
les fonts abans de respondre.

Ajuda a resoldre dubtes, comparar formulacions, trobar sinònims i examinar
exemples d'ús escrit. No és un corrector de documents sencers ni un servei
oficial de l'IEC. Revisa sempre les fonts i els matisos de la resposta.

## Fonts

| Font | Què aporta |
|---|---|
| [Optimot](https://aplicacions.llengua.gencat.cat/llc/AppJava/index.html) | Criteris sobre gramàtica, construcció, registre i lèxic |
| [Corpus de consultes de l'IEC](https://consultes-linguistiques.iec.cat/) | Respostes curades a dubtes reals, amb enllaços a les fonts |
| [DIEC](https://dlc.iec.cat/) | Lèxic normatiu i accepcions |
| [ésAdir](https://www.esadir.cat/) | Estil de la CCMA, pronunciació i noms propis |
| [BDLex](https://bdlex.iec.cat/) | Diccionaris històrics i dialectals, inclòs el DCVB |
| [OIEC](https://oiec.iec.cat/) i gramàtiques de l'IEC | Ortografia, gramàtica bàsica i gramàtiques de referència |
| [CTILC](https://ctilc.iec.cat/) | Ús escrit, contextos, col·locacions i dispersió |
| [Softcatalà](https://www.softcatala.org/diccionari-de-sinonims/) i [Jané](https://sinonims.iec.cat/) | Sinònims; Jané separa accepcions numerades |
| [Diccionari anglès-català de Softcatalà](https://github.com/Softcatala/diccionari-angles-catala) | Equivalents per a mots i locucions anglesos, amb accepcions i marques d'ús |
| [Llista de Xavier Pàmies](https://diccxpamies.xarxa.cat/) | Solucions de traducció anglès-català i glossaris literaris |
| [DIRELEX](https://direlex.softcatala.org/) | Alternatives lèxiques contextualitzades, notes d'ús i fraseologia; dades CC BY-NC 4.0 |
| [DSFF](https://dsff.uab.cat/) | Frases fetes, conceptes i relacions de sentit; dades CC BY-NC-SA 4.0 |
| [PCCD](https://pccd.dites.cat/) | Paremiotipus, variants i fonts de dites i refranys; dades sota CC BY-NC-SA 4.0 |
| [Conjugador de Softcatalà](https://www.softcatala.org/conjugador-de-verbs/) | Formes verbals amb marques territorials |

## Eines MCP

El servidor exposa **37 eines**, agrupades per tipus de consulta:

| Àmbit | Eines |
|---|---|
| Optimot | `optimot_cerca`, `optimot_fitxa` |
| Consultes i recursos de l'IEC | `consultes_iec`, `diec_consulta`, `jane_cerca`, `oiec_cerca`, `oiec_text`, `gramatica_cerca`, `gramatica_text` |
| Altres diccionaris i recursos | `esadir_consulta`, `esadir_fitxa`, `bdlex_consulta`, `conjugador_consulta`, `cerca_sinonims`, `direlex_cerca`, `dsff_cerca`, `pamies_cerca`, `engcat_cerca`, `pccd_cerca`, `pccd_fitxa` |
| Cerca i context del CTILC | `cerca`, `cerca_frase`, `cerca_patro`, `cerca_forma`, `cerca_lema`, `continuar_cerca`, `context` |
| Anàlisi del CTILC | `collocacions`, `collocacions_forma`, `dispersio_cronologica`, `dispersio_dialectal`, `dispersio_general` |
| Corpus i diagnòstic del CTILC | `filtres_disponibles`, `obres`, `xifres`, `etiquetes`, `salut` |

Les eines de Softcatalà (`cerca_sinonims`, `engcat_cerca`) i DIRELEX
(`direlex_cerca`) necessiten índexs locals opcionals:

| Eina | Dades que cal instal·lar |
|---|---|
| `cerca_sinonims` | Diccionari de sinònims de Softcatalà |
| `engcat_cerca` | Diccionari anglès-català de Softcatalà |
| `direlex_cerca` | Diccionari DIRELEX |

Sense aquestes dades, les altres eines continuen disponibles; les tres eines
afectades indiquen que no tenen l'índex instal·lat. Consulta les seccions
d'instal·lació més avall. Per als paràmetres, formats de resposta i limitacions
de cada eina, consulta la [referència tècnica](docs/referencia.md).

### Exemples de preguntes

- «És correcte dir *tinc que anar a casa*? Quina alternativa recomanes i per
  què?» — cerca un criteri gramatical i cita la font.
- «Quina diferència hi ha entre *un somriure maliciós* i *un somriure de mala
  fe*?» — contrasta el sentit i, si escau, els exemples del CTILC.
- «Quines alternatives tinc per a *maliciós* a *un somriure maliciós*?» —
  proposa sinònims segons el context i n'explica els matisos.
- «Com traduiries *bank* parlant de la vora d'un riu?» — tria l'accepció
  pertinent del diccionari anglès-català.

## Instal·lació ràpida

Necessites tenir instal·lat [uv](https://docs.astral.sh/uv/getting-started/installation/) i Git.

### OpenCode

Afegeix aquesta configuració a `opencode.jsonc` del projecte o al fitxer global
de configuració. Si ja tens un fitxer, integra-hi només l'entrada `llengua`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "llengua": {
        "type": "local",
        "command": [
          "uvx",
          "--from",
          "git+https://github.com/papersvells/llengua-mcp.git",
          "llengua-mcp"
        ],
        "timeout": { "execution": 60000 },
        "codemode": false
      }
    }
  }
}
```

Comprova la connexió amb `opencode mcp list` o `/mcps`. Si OpenCode no troba
`uvx`, configura'n la ruta absoluta.

### Claude Code

```sh
claude mcp add --scope user --transport stdio llengua -- \
  uvx --from git+https://github.com/papersvells/llengua-mcp.git llengua-mcp
claude mcp get llengua
```

A Claude Code, comprova l'estat amb `/mcp`. Més informació a la
documentació de [Claude Code](https://code.claude.com/docs/en/mcp).

### Codex

```sh
codex mcp add llengua -- \
  uvx --from git+https://github.com/papersvells/llengua-mcp.git llengua-mcp
codex mcp list
```

Consulta la [documentació MCP de Codex](https://developers.openai.com/codex/mcp/)
per veure l'estat de la connexió.

### Antigravity

A l'Antigravity App, obre **Customizations → Installed → MCP Servers** i fes
servir **Copy Config File Path** per trobar `mcp_config.json`. Afegeix-hi
l'entrada següent dins de `mcpServers`, conservant la resta de configuració:

```json
{
  "mcpServers": {
    "llengua": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/papersvells/llengua-mcp.git",
        "llengua-mcp"
      ]
    }
  }
}
```

Comprova l'estat al gestor de servidors MCP. Consulta la documentació
[actual d'Antigravity](https://antigravity.google/docs/mcp); els noms de menús
poden variar entre l'App, l'IDE i la CLI.

### Pi i altres clients

Pi necessita una extensió compatible amb servidors MCP; la configuració depèn
de l'extensió. En qualsevol client MCP que admeti transport local `stdio`,
configura `uvx` com a comanda i aquests arguments:

```text
--from
git+https://github.com/papersvells/llengua-mcp.git
llengua-mcp
```

Consulta la documentació del client o de l'extensió per saber on introduir-los.

## Comprova que funciona

Quan el client indiqui que Llengua està connectat, pregunta:

> És correcte dir «tinc que anar a casa»? Consulta les fonts i explica'm
> l'alternativa.

Comprova que l'assistent ha fet servir les eines i cita les fonts, no només que
ha generat una resposta. La primera execució amb `uvx` pot trigar una mica
perquè descarrega el paquet i prepara l'entorn.

## Fixar o instal·lar una versió

Les configuracions anteriors segueixen la versió més recent del repositori.
Per fixar una release, afegeix el tag a l'URL de Git que segueix `--from`.
Per exemple, per executar la **1.1.0**:

```sh
uvx --from 'git+https://github.com/papersvells/llengua-mcp.git@v1.1.0' llengua-mcp
```

En una configuració MCP existent, canvia de la mateixa manera el valor de
`--from`. També pots descarregar el
[wheel de la versió 1.1.0](https://github.com/papersvells/llengua-mcp/releases/download/v1.1.0/llengua_mcp-1.1.0-py3-none-any.whl)
des de la [pàgina de la release](https://github.com/papersvells/llengua-mcp/releases/tag/v1.1.0)
i instal·lar-lo amb:

```sh
python -m pip install llengua_mcp-1.1.0-py3-none-any.whl
```

Després de la instal·lació, configura el client MCP perquè executi la comanda
`llengua-mcp`. Cal Python 3.11 o posterior.

## Instruccions opcionals per a l'assistent

El servidor exposa eines MCP, però no determina per si sol com ha de respondre
cada assistent. Pots copiar o adaptar el fitxer
[`AGENTS-proposat.md`](AGENTS-proposat.md) a les instruccions del teu client
perquè seleccioni les eines adequades, presenti les fonts consultades i
distingeixi la informació documentada de les recomanacions. És una plantilla
orientativa, no una configuració que s'apliqui automàticament en instal·lar
Llengua MCP.

## Sinònims de Softcatalà (opcional)

Les eines de consulta funcionen sense baixar aquestes dades; només
`cerca_sinonims` necessita el fitxer local. Per instal·lar-lo al directori de
dades de l'usuari:

```sh
uvx --from git+https://github.com/papersvells/llengua-mcp.git llengua-mcp-fetch-sinonims
```

## Diccionari anglès-català de Softcatalà (opcional)

Instal·la les dades locals per activar `engcat_cerca`:

```sh
uvx --from git+https://github.com/papersvells/llengua-mcp.git llengua-mcp-fetch-engcat
```

La comanda crea un índex local a partir de l'XML d'una revisió fixada. Si fas
servir `LLENGUA_DATA_DIR`, configura el mateix directori al client MCP i a la
comanda d'instal·lació.

Per exemple, pregunta «Com en dic, de *bank*, si parlo de la vora d'un riu?».
L'eina cerca el mot o la locució sencera; no tradueix frases ni documents.
Si l'índex local no troba el terme, l'eina consulta la cerca web de Softcatalà,
que també pot trobar formes flexionades i locucions. La resposta identifica
els resultats web i enllaça la cerca.

## DIRELEX (opcional)

Per consultar el Diccionari de recursos lexicals, instal·la les dades locals:

```sh
uvx --from git+https://github.com/papersvells/llengua-mcp.git llengua-mcp-fetch-direlex
```

## Consells i límits

- Dona la frase sencera i explica el registre o el matís que busques.
- Demana que l'assistent consulti i citi fonts; les respostes poden contenir
  errors o diferir segons el model.
- Distingeix norma, registre i recomanacions d'estil.
- El CTILC recull textos escrits: una ocurrència no demostra correcció ni ús
  quotidià, i un zero no demostra que una expressió no existeixi.
- Les consultes s'envien als portals externs. Evita incloure-hi informació
  sensible; el projecte limita el ritme i no fa descàrregues massives.

## Privacitat, fonts i llicència

El servidor s'executa a l'ordinador de l'usuari, però consulta fonts externes
per Internet. Les dades dels diccionaris de Softcatalà i del DIRELEX són locals
un cop baixades.
El codi es distribueix sota llicència MIT; les dades i els serveis consultats
poden tenir condicions diferents. Consulta [`NOTICE`](NOTICE) per les fonts,
llicències i atribucions. Llengua-mcp no és un producte oficial de l'IEC, la CCMA
ni Softcatalà.

Per a la referència completa de les eines, les variables d'entorn, els formats
de resposta i les limitacions, consulta [`docs/referencia.md`](docs/referencia.md).
