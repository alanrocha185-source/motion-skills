# Motion Skills — Studio 9:16 (Antigravity, Claude Code, Cursor, Codex & Outras IAs)

Coleção de **3 Skills** profissionais para produção de vídeos verticais 9:16 (HyperFrames / GSAP / After Effects / Blender / Python):

1. **`clean-3d-ui-motion`** — Clean 3D UI Motion Graphics, Bento Grid 3D, Liquid Glass UI, SaaS/Fintech showcases, Kinetic Typography e rotoscopia/cutouts limpos (60fps/30fps com motion blur real).
2. **`earnedits-viral-motion`** — Replicação do estilo viral **EarnEdits** (Colagem Documental + Rotoscopia híbrida 15fps, Clean 3D UI Dark/Light 30fps e Museum Collage 3D Studio Lighting), curvas Speed-Graph, Selective Color Pop e análise frame a frame.
3. **`documentary-collage-motion`** — Engine de colagem mista documental 9:16 (Vox / EarnEdits / Hedy Lamarr / History of Money): entradas físicas, Speed-Blur Seam Law, rotoscopia 35mm, props PBR em Blender, transições Torn-Paper Rip & Hollow Portal e QA visual em 3 Gates.
   > *Créditos*: Baseada no repositório original [`99phx/documentary-collage-motion`](https://github.com/99phx/documentary-collage-motion) (Licença MIT — Paul Dantas).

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

---

## Instalação Manual por Plataforma

Basta copiar as pastas dentro de `skills/` (`clean-3d-ui-motion`, `earnedits-viral-motion`, `documentary-collage-motion`) para o diretório de skills da sua IA:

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
    ├── clean-3d-ui-motion/
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/
    ├── earnedits-viral-motion/
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/
    └── documentary-collage-motion/
        ├── LICENSE
        ├── SKILL.md
        ├── agents/
        ├── references/
        ├── rules/
        └── scripts/
```
