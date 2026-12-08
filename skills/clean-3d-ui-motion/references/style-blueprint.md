# Style Blueprint — Clean 3D UI Motion & Kinetic Typography (Referências Decodificadas)

Baseado na engenharia reversa frame a frame (FFprobe + K-Means HEX + Optical Flow Farneback) das 4 referências master.

---

## 1. Perfis dos 4 Sub-Estilos Replicáveis

### Sub-Estilo A — Royal Purple SaaS & Liquid Glass (`60 FPS`, ref. NatDemy)
- **Atmosfera**: alternância de capítulos claros (`#FBF8FD → #ECE4F8`), roxo vibrante com grid (`#692AB9 → #532093`), pastel editorial (`#F6EDE6 → #E6C3B8`) e dark mode neon (`#2A0048 → #1C002B`).
- **Assinaturas visuais**:
  - **Zoom-Through em Smartphone → Liquid Glass Pill**: câmera mergulha na tela do iPhone (`active=0.67s`, `peak_pos=0.55`, `aggressiveSCurve`), gera anel refrativo (`Displacement Map / CC Lens`) que se estica em pílula de vidro com borda especular branca e texto refratado.
  - **Cascata de Cartões Translúcidos**: cards pastel/vidro deslizam em paralaxe horizontal revelando tópicos por `clip-path`.
  - **Cubo 3D → Dashboard**: cubo metálico cai com feixe de luz, gira e se achata em painel 3D.
  - **Pullback 3D de Tela**: fundo inteiro encolhe revelando que era a tela de um iPhone em ângulo (`rotationY: -12°`) com pills extrudadas saindo em cascata diagonal (`-7°`).
  - **Morph de Ícones 3D Matte**: cadeado → microchip com circuitos `Trim Paths` → rede hexagonal de nós.
  - **Reveal Final Extrudado Branco**: logo branco em extrusão 3D com sombra longa macia que ganha cor no impacto.

### Sub-Estilo B — Ice-Blue Editorial Fintech & Mind-Map 3D (`30 FPS`, ref. GatesFX)
- **Atmosfera**: gradiente azul-gelo iluminado (`#F3F6FD → #E3EAFD → #CFDBFC`), acento azul elétrico (`#1D63F2`) e alerta magenta/vermelho (`#D82E75`). Apenas **7,8% de frames estáticos**.
- **Assinaturas visuais**:
  - **Rack Focus 3D (DoF)**: logo acrílico 3D sai de `Camera Lens Blur` pesado para nítido enquanto elementos de apoio (`?`) orbitam em camadas Z distintas (primeiro plano desfocado).
  - **Tipografia Sincronizada na Voz**: entrada palavra a palavra com micro-elevação (`+18px → 0`, `snappyExpoOut`) e inclinação suave do container (`±3°`).
  - **Borda Tracejada Luminosa**: card branco com *marching ants* azul + *outer glow* suave.
  - **Árvore Mind-Map 3D Isométrica**: câmera inclinada (`rotationZ: -6° → +5°`) faz pan sedoso (`1.50s`, `silkyCameraGlide`) acompanhando conectores Bezier azuis desenhados em tempo real (`Trim Paths`) ligando cards com recortes limpos de produtos.
  - **Lista Física de Badges Pastel**: cada novo badge empurra sutilmente os anteriores para cima.
  - **Sublinhado Hand-Drawn**: traço duplo em zigue-zague desenhado sob a frase-chave via `Trim Paths`.

### Sub-Estilo C — 60 FPS Bento Grid 3D Plano-Sequência (`60 FPS`, ref. BentoWidgets)
- **Atmosfera**: plano-sequência único (`0 cortes`) sobre grid arquitetônico azul-petróleo iluminado radialmente (`#6399AB → #3E7EA5 → #11282F`).
- **Assinaturas visuais**:
  - **Pullback 3D Contínuo**: inicia em close isométrico inclinado e corrige gradualmente até enquadrar toda a grade Bento perfeitamente de frente.
  - **Widgets 3D com Bevel & Sombra de Contato**: entrada `elasticPop` (`peak_pos=0.25`) + **micro-animações internas rodando em paralelo** (calendário com dias acendendo, bússola com física de mola, clima com mask-reveal, mapa GPS em movimento, gráfico de ações com linha `Trim Paths` + ponta neon brilhante, carrossel de ícones trocando com motion blur horizontal a cada `0.7s`).

### Sub-Estilo D — Minimalist Pure-White Fintech UI (`30 FPS`, ref. WiseUI)
- **Atmosfera**: fundo branco puro (`#FEFEFE`), superfícies `#F3F3F3`, acentos verde neon (`#43D60E` / `#258002`) e azul iOS (`#0C79F4`). Ritmo musical seco e preciso.
- **Assinaturas visuais**:
  - **Cursor Interativo + Ripple Expand**: cursor clica/arrasta barra verde que explode em ondas concêntricas revelando o próximo card.
  - **Whip-Pan de Fotos → Liquid Mask Morph → Botão `"Done ✓"`**: 3 fotos entram escalonadas com blur horizontal pesado (`peak_pos=0.11`), passam por máscara orgânica ondulada e morpham no botão verde com halo duplo.
  - **Explosive 7-Frame Triangle Wipe**: triângulo verde dispara de baixo para cima em `0.23s` (`peak_speed=125px/f`, shutter `240°–270°`), levando a pílula `"Let's go!!"` que se contrai em círculo `✓`.
  - **Echo Ghosting 3D**: ícone de documento azul entra deixando `6–8` rastros translúcidos (`Echo` effect).
  - **Cards 3D + Odômetro + Scissor-Slice**: números sobem com `tabular-nums` + blur vertical enquanto a câmera inclina; saída cortada por linha pontilhada horizontal.
  - **Chat iOS Real (Typewriter)**: bolha `•••` morphando em pergunta azul → zoom-out revelando inbox com mensagens digitando em tempo real.

---

## 2. Tabela Mestre de Curvas (Speed Graph)

| Curva | Uso | AE Influence (`Out / In`) | CSS `cubic-bezier` | GSAP |
| :--- | :--- | :--- | :--- | :--- |
| `snappyExpoOut` | Entradas de UI, texto, cards | `10% / 88%` | `cubic-bezier(0.16, 1, 0.3, 1)` | `expo.out` |
| `aggressiveSCurve` | Zoom-through, troca de cena | `82% / 85%` | `cubic-bezier(0.85, 0, 0.15, 1)` | `expo.inOut` |
| `silkyCameraGlide` | Pan Mind-Map, pullback Bento | `72% / 78%` | `cubic-bezier(0.76, 0, 0.24, 1)` | `power3.inOut` |
| `elasticPop` | Pop de widgets e botões | Overshoot `105%` + `75% In` | `cubic-bezier(0.22, 1.25, 0.36, 1)` | `back.out(1.4)` |
| `whipOut` | Saída acelerada para corte | `85% / 0%` | `cubic-bezier(0.7, 0, 1, 1)` | `power4.in` |
| `explosiveWipe` | Wipes de 6–8 frames (`240°` blur) | `15% / 90%` | `cubic-bezier(0.12, 1, 0.22, 1)` | `power4.out` |

---

## 3. Receitas de Efeitos (AE & CSS/GSAP)

1. **Liquid Glass Pill**:
   - **AE**: Adjustment Layer mascarada em rounded rect com `Gaussian Blur (18)` + `Displacement Map` (mapa radial sutil nas bordas) + Shape Layer com stroke gradiente branco `1.5px` (topo-esquerda brilhante) + `Drop Shadow (Opacity 35%, Dist 18, Softness 40)`.
   - **CSS/GSAP**: `backdrop-filter: blur(18px) saturate(140%)`, `background: linear-gradient(135deg, rgba(255,255,255,0.28), rgba(255,255,255,0.06))`, `border: 1.5px solid rgba(255,255,255,0.45)`, `box-shadow: inset 0 2px 6px rgba(255,255,255,0.5), 0 18px 36px rgba(15,5,40,0.35)`.
2. **Odômetro Numérico Suave**:
   - Sempre usar `font-variant-numeric: lining-nums tabular-nums` (evita tremedeira horizontal).
   - Aplicar `Directional Blur` vertical de `0 → 14px → 0` proporcional à velocidade de troca do valor.
3. **Recorte Limpo (Anti-Halo) & Rotoscopia Sem Flicker**:
   - Stills: `rembg` (`birefnet-general`, `CPUExecutionProvider`) → manter componente principal se aplicável → `cv2.erode` 1–2px no canal Alpha → `GaussianBlur(3,3)` apenas na borda para `feather` suave de `0.8px` → desaturação/premultiplicação de borda para eliminar franja branca.
   - Vídeo: extração PNG via FFmpeg → `rembg` (`u2net_human_seg` para pessoas) frame a frame sequencial → **suavização temporal do canal Alpha** (`0.2*A[t-1] + 0.6*A[t] + 0.2*A[t+1]`) para zerar tremulação nas bordas → reempacotamento em `prores_ks -profile:v 4444 -pix_fmt yuva444p10le`.
