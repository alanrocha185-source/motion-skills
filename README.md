# Motion Skills — Studio 9:16 (Antigravity, Claude Code, Cursor, Codex & Outras IAs)

Coleção de **4 Skills** profissionais com nomenclatura direta para produção de vídeos verticais 9:16 (HyperFrames / GSAP / Three.js / After Effects / Blender / Python):

| # | Pasta / Nome da Skill | Tipo de Vídeo que Produz | Referências / Estilo |
| :-: | :--- | :--- | :--- |
| **01** | **`01-ui-apps-bento-3d`** | **UI, Apps, SaaS, Fintech & Bento Grids 3D** (`60fps`/`30fps` com *Liquid Glass*, *Mind-Maps* isométricos, tipografia cinética e recortes/rotoscopia limpos). | Apple, Linear, Wise, NatDemy, GatesFX |
| **02** | **`02-anuncio-marca-dinamico`** | **Comerciais & Anúncios Rápidos de Marca** (`24/30fps`, cortes de `0.8s–1.16s`, objetos 3D reais em *Three.js PBR*, continuidade física, *echo waves* de silhueta e 18 transições *morph*). | LATAM, iFood, Mercado Pago, Havaianas, McDonald's |
| **03** | **`03-vox-documentario-papel`** | **Documentário de Colagem Tátil & Papel (Estilo Vox)**: jornais rasgados, livros contábeis, mão com caneta riscando caminho SVG ao vivo, carimbos, balanças 3D (Blender PBR), arquivos 35mm P&B e rasgo de papel (`10fps` CRT / `12fps` Pergaminho). | Vox (*Explained* / *America*), Hedy Lamarr, History of Money, Zipper |
| **04** | **`04-earnedits-viral-zdepth`** | **Shorts Virais & Dioramas 2.5D com Profundidade Z**: 4 planos ópticos (`Z0–Z3` com *bokeh* na lente), rotoscopia (texto/logos atrás do sujeito e fita neon 3D), viradas dramáticas de cor e análise forense frame a frame (`12fps`, `15fps`, `30fps` ou híbrido). | EarnEdits (*Mona Lisa*, *Sequoia*, *The Odyssey*, *Netflix*, *The Scream*) |

> *Créditos da skill `03-vox-documentario-papel`*: Baseada no repositório original [`99phx/documentary-collage-motion`](https://github.com/99phx/documentary-collage-motion) (Licença MIT — Paul Dantas).

---

## Instalação Rápida em Qualquer IA

### Opção 1: Via `npx skills` (Universal — Claude Code, Cursor, Codex, Antigravity, Windsurf, etc.)

```bash
npx skills add alanrocha185-source/motion-skills
```

### Opção 2: Script Automático (Windows PowerShell)

```powershell
git clone https://github.com/alanrocha185-source/motion-skills.git
cd motion-skills
.\install.ps1
```

### Opção 3: Script Automático (macOS / Linux)

```bash
git clone https://github.com/alanrocha185-source/motion-skills.git
cd motion-skills
chmod +x install.sh && ./install.sh
```

*(Os instaladores removem automaticamente os nomes antigos caso já existam na máquina, evitando duplicidade.)*

---

## Instalação Manual por Plataforma

Basta copiar as pastas dentro de `skills/` (`01-ui-apps-bento-3d`, `02-anuncio-marca-dinamico`, `03-vox-documentario-papel`, `04-earnedits-viral-zdepth`) para o diretório de skills da sua IA:

| IA / Ferramenta | Caminho Global (todos os projetos) | Caminho Local (apenas 1 projeto) |
| :--- | :--- | :--- |
| **Antigravity** | `~/.gemini/config/skills/` | `.gemini/skills/` |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` |
| **Cursor** | `~/.cursor/skills/` | `.cursor/skills/` |
| **OpenAI Codex** | `~/.codex/skills/` | `.codex/skills/` |
| **Windsurf** | `~/.codeium/windsurf/skills/` | `.windsurf/skills/` |
| **ChatGPT / Gemini Web / Claude Web** | Envie o arquivo `SKILL.md` (+ pasta `references/` se desejar) no chat ou adicione em *Custom Instructions / Projects*. | — |

---

## Estrutura do Repositório

```text
motion-skills/
├── README.md
├── install.ps1
├── install.sh
└── skills/
    ├── 01-ui-apps-bento-3d/
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/
    ├── 02-anuncio-marca-dinamico/
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/
    ├── 03-vox-documentario-papel/
    │   ├── LICENSE
    │   ├── SKILL.md
    │   ├── agents/
    │   ├── references/
    │   ├── rules/
    │   └── scripts/
    └── 04-earnedits-viral-zdepth/
        ├── SKILL.md
        ├── references/
        └── scripts/
```
