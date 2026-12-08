# Playbook Completo de Produção — Passo a Passo Replicável (Para Qualquer Ideia)

Este documento registra exatamente o fluxo de engenharia que levou à produção e aprovação de vídeos 9:16 em **60 FPS com qualidade de estúdio**, garantindo que possamos aplicar a mesma maestria técnica para **qualquer tema novo**, sempre criando uma **identidade visual autoral própria** (nunca clonando templates).

---

## Regra Autoral (Anti-Cópia)
> **Replica-se a ENGENHARIA de movimento, nunca a skin pronta.**

Ao receber qualquer novo tema ou roteiro:
1. **Proibido copiar o layout ou paleta de um vídeo anterior** (a menos que o usuário peça explicitamente uma réplica).
2. **Crie um Território Visual Próprio** nascido do assunto:
   - Escolha uma **atmosfera de luz própria** (ex: *Obsidian Bioluminescence*, *Warm Editorial Sand*, *Emerald Surgical Glass*, *Solar Minimalism*, *Nocturnal Telemetry*).
   - Escolha uma **geometria de fundo própria** (grid radial/orbital, linhas de horizonte, pontos topográficos, malha de luz suave — nunca fundo liso morto).
   - Escolha uma **assinatura material própria** (vidro fumê com borda âmbar, cerâmica fosca, acrílico translúcido, metal escovado).
3. **Preserve 100% da Engenharia de Movimento**:
   - 60 FPS reais (ou 30 FPS + Motion Blur `180°–270°`), zero frames estáticos mortos, curvas Speed Graph medidas, profundidade 3D, micro-animações simultâneas e áudio/SFX sincronizado no frame exato.

---

## Passo a Passo Exato de Execução (6 Fases)

### Fase 1 — Conceito, Roteiro e Território Visual
1. Defina o objetivo, duração (`10s–35s`), FPS (`60fps`), resolução (`720×1280` preview ou `1080×1920` master).
2. Apresente **sempre** o planejamento no formato padrão **`PLANO DE EDIÇÃO · ANTIGRAVITY`** (tabela enxuta de 6 colunas, leitura instantânea em 2–5 palavras por célula):

| BEAT | TEMPO | DURAÇÃO | NARRAÇÃO | CENÁRIO | MOVIMENTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | `0,0–1,0 s` | `1,0 s` | ***"Frase curta"*** | Fundo + elemento | Movimento + transição |

- **Regra de concisão**: `NARRAÇÃO` em itálico/negrito entre aspas; `CENÁRIO` e `MOVIMENTO` diretos ao ponto (nunca blocos de texto longos dentro da tabela). Detalhes de engenharia (curvas exatas, HEX, timestamps de SFX) ficam na implementação técnica.

### Fase 2 — Assets, Recortes e Rotoscopia (se houver mídia real)
- Para ícones, gráficos, mapas, anéis e HUDs: prefira **SVG inline vetorial** (nitidez infinita mesmo em zoom 3D de `150%+`).
- Para fotos/produtos reais: execute `scripts/cutout_and_roto.py cutout --erode 1 --shadow` e valide o `*_qa_checkerboard.jpg`.
- Para vídeo com pessoa/objeto na frente de textos/UI: execute `scripts/cutout_and_roto.py roto --temporal-window 3` (sempre sequencial em CPU) e valide o `roto_qa_checkerboard.jpg`.

### Fase 3 — Construção da Composição 3D (HyperFrames + GSAP ou After Effects JSX)
Regras técnicas validadas em produção (evitam 100% dos bugs de render):
1. **Câmera 3D sem sobreposição de tweens**:
   - Todas as animações da câmera (`#world`) devem ser **encadeadas ponta a ponta** (`t0 + dur == proximo_t0`) — ZERO sobreposição de tempo em `x, y, scale, rotationX, rotationY, rotationZ`!
2. **Tamanho máximo de planos 3D**:
   - Planos de fundo com `transform-style: preserve-3d` (ex: grid ou anéis de fundo) devem ficar dentro de **`<= 3.5×` o tamanho do stage** (ex: `1400×2200` para stage `720×1280`), evitando estouro de memória GPU no Chromium.
3. **Curvas Speed Graph obrigatórias**:
   - Entradas UI: `expo.out` ou `back.out(1.4)`
   - Transições de câmera: `power3.inOut` ou `expo.inOut`
   - Números e gráficos vivos: `onUpdate` com `path.getPointAtLength(p * L)` para travar ponto laser brilhante na ponta exata do traço + `tabular-nums` nos odômetros.
4. **Respiração final (Zero Static Holds)**:
   - Mesmo no beat de fechamento, mantenha um *drift* suave de câmera (`scale 1.00 → 1.02`, `rotationX/Y ±1.2°`) e pulso sutil nos elementos luminosos.

### Fase 4 — Áudio & Sound Design Sincronizado (`generate_audio.py`)
1. Gere uma trilha/cama sonora coerente com o tema + SFX posicionados nos **exatos segundos** das entradas de cada elemento (pops suaves, whooshes estéreo nas curvas de câmera, ticks em contadores, impacto grave no clímax).
2. Normalize com soft-limiter (`tanh` + pico em `-1.5 dBFS`) e monte via `<audio id="master-audio" src="audio/mix.wav" data-start="0" data-duration="...">`.

### Fase 5 — Lint Obrigatório + Render Determinístico 60 FPS
1. Rode `npx -y hyperframes lint <pasta>` e corrija **todos os erros e avisos críticos** (especialmente `overlapping_gsap_tweens` e `three_d_layer_far_larger_than_stage`).
2. Renderize em 60 FPS com Motion Blur ativo (`data-motion-blur="on"`):
   ```powershell
   npx -y hyperframes render <pasta> -o <pasta>/<saida>_60fps.mp4
   ```

### Fase 6 — Gate de Auto-Aprovação (Direção de Arte Implacável)
1. Rode `scripts/qa_verify_video.py --input <saida>_60fps.mp4 --outdir <pasta>/qa_out`.
2. Abra **tanto** `qa_contact_sheet.jpg` **quanto** o `.mp4` final via `read_file`.
3. Avalie rigorosamente os **5 critérios de aprovação**:
   - **[C1] Originalidade**: tem identidade visual própria (não parece clone de vídeo anterior)?
   - **[C2] Enquadramento & Margens**: nenhum texto cortado nas bordas, hierarquia limpa, respiro visual?
   - **[C3] Fluidez & Momentum**: câmera sem trancos, transições conectadas, micro-animações ativas?
   - **[C4] Materialidade & Luz**: iluminação atmosférica, profundidade 3D, bordas/sombras refinadas?
   - **[C5] Sincronia Áudio/Visual**: SFX e pulso alinhados aos picos de movimento?
4. **Decisão**:
   - Se **qualquer critério falhar** → **REPROVADO**: liste exatamente o que falhou, corrija no código, re-renderize e passe pelo Gate novamente.
   - Se **todos os 5 passarem** → **APROVADO** e pronto para entrega!
