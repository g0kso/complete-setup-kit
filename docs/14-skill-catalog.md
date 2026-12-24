# 14. Skill catalog

Every public skill we installed while building this setup, with its original address: 132 rows, 29 repos. The files are **not** here; each link goes to the source. All links opened on 24 December 2026.

## Read this first

- **Do not install them all.** Two similar skills compete for the same job, and a long list weighs down every chat. Pick one per area and write it in the [skill map](08-skills-and-memory.md).
- **Three are enough to start:** karpathy-guidelines (simple changes), graphify (code map), security-audit (security).
- **Being listed is not an endorsement.** Read the files before installing: scripts, network calls, external services and license.
- **Skills change.** Some were rewritten after we installed them. Write the commit ID you installed in the map.
- Some connect to external services that cost money or need an account. Never paste a key into a chat.

## How to install

1. Open the link and read `SKILL.md` and the folders next to it.
2. Copy the whole folder to `~/.claude/skills/<name>/` (all projects) or `<repo>/.claude/skills/<name>/` (one project).
3. Open a new chat, type `/` and check that the name appears.

If the repo is also offered as a plugin, follow its own README. For searching and installing in bulk there is the [vercel-labs/skills](https://github.com/vercel-labs/skills) tool.

## Code, review and security

| Skill | What it does | Repo |
|---|---|---|
| [karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills/tree/HEAD/skills/karpathy-guidelines) | Simple, narrow code changes; makes assumptions explicit | [multica-ai](https://github.com/multica-ai/andrej-karpathy-skills) |
| [graphify](https://github.com/safishamsi/graphify/tree/HEAD/skills/graphify) | Builds a map of the code and answers questions before files are opened | [safishamsi](https://github.com/safishamsi/graphify) |
| [security-audit](https://github.com/cloudflare/security-audit-skill/tree/HEAD/skills/security-audit) | Security review of a codebase | [cloudflare](https://github.com/cloudflare/security-audit-skill) |
| [security-audit](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/security-audit) | Bundles security audit steps into one workflow | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [claude-settings-audit](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/claude-settings-audit) | Reads a repo and suggests Claude Code permission settings | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [llm-council](https://github.com/tenfoldmarc/llm-council-skill) | Weighs a hard decision from several points of view | [tenfoldmarc](https://github.com/tenfoldmarc/llm-council-skill) |
| [caveman](https://github.com/JuliusBrussee/caveman/tree/HEAD/skills/caveman) | Shortens answers to spend fewer tokens | [JuliusBrussee](https://github.com/JuliusBrussee/caveman) |
| [ultracave](https://github.com/JuliusBrussee/caveman/tree/HEAD/skills/ultracave) | An even terser version of the same idea | [JuliusBrussee](https://github.com/JuliusBrussee/caveman) |
| [find-skills](https://github.com/vercel-labs/skills/tree/HEAD/skills/find-skills) | Finds and installs a skill for the job | [vercel-labs](https://github.com/vercel-labs/skills) |
| [claude-wrapped](https://github.com/nateherkai/claude-wrapped) | Summarizes your Claude Code usage | [nateherkai](https://github.com/nateherkai/claude-wrapped) |

## Web, research and notes

| Skill | What it does | Repo |
|---|---|---|
| [browser-harness](https://github.com/browser-use/browser-harness/tree/HEAD/skills/browser-harness) | Lets the agent drive a browser | [browser-use](https://github.com/browser-use/browser-harness) |
| [agent-reach](https://github.com/Panniantong/Agent-Reach) | Fetches content from social networks, video sites and the web | [Panniantong](https://github.com/Panniantong/Agent-Reach) |
| [seek-and-analyze-video](https://github.com/kennyzheng-builds/seek-and-analyze-video) | Finds and analyzes videos (needs an external service) | [kennyzheng-builds](https://github.com/kennyzheng-builds/seek-and-analyze-video) |
| [defuddle](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/defuddle) | Turns a web page into clean text | [kepano](https://github.com/kepano/obsidian-skills) |
| [obsidian-markdown](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/obsidian-markdown) | Obsidian note format | [kepano](https://github.com/kepano/obsidian-skills) |
| [obsidian-bases](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/obsidian-bases) | Obsidian database views | [kepano](https://github.com/kepano/obsidian-skills) |
| [obsidian-cli](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/obsidian-cli) | Manages a vault from the command line | [kepano](https://github.com/kepano/obsidian-skills) |
| [json-canvas](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/json-canvas) | Linked canvas files | [kepano](https://github.com/kepano/obsidian-skills) |

## Interface and brand design

| Skill | What it does | Repo |
|---|---|---|
| [frontend-design](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design) | Distinctive, careful interfaces | [anthropics](https://github.com/anthropics/skills) |
| [shadcn](https://github.com/shadcn-ui/ui/tree/HEAD/skills/shadcn) | Working with shadcn/ui components | [shadcn-ui](https://github.com/shadcn-ui/ui) |
| [brand](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/brand) | Brand voice and rules | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [design](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/design) | Logo, identity and visual design | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [design-system](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/design-system) | Color, type and spacing tokens | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [ui-styling](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/ui-styling) | Interface styling | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [banner-design](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/banner-design) | Banners and covers | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [slides](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/slides) | HTML slides | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [kpi-dashboard-design](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/kpi-dashboard-design) | KPI dashboard design | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [emil-design-eng](https://github.com/emilkowalski/skills/tree/HEAD/skills/emil-design-eng) | Rules for fine interface craft | [emilkowalski](https://github.com/emilkowalski/skills) |
| [apple-design](https://github.com/emilkowalski/skills/tree/HEAD/skills/apple-design) | Principles of fluid, physical interfaces | [emilkowalski](https://github.com/emilkowalski/skills) |
| [break-ui](https://github.com/emilkowalski/skills/tree/HEAD/skills/break-ui) | Stress-tests UI with worst-case data | [emilkowalski](https://github.com/emilkowalski/skills) |
| [pick-ui-library](https://github.com/emilkowalski/skills/tree/HEAD/skills/pick-ui-library) | Choosing a UI library | [emilkowalski](https://github.com/emilkowalski/skills) |
| [prototype](https://github.com/emilkowalski/skills/tree/HEAD/skills/prototype) | Builds several drafts of a screen side by side | [emilkowalski](https://github.com/emilkowalski/skills) |
| [mobile-native](https://github.com/emilkowalski/skills/tree/HEAD/skills/mobile-native) | Makes a web app feel native on a phone | [emilkowalski](https://github.com/emilkowalski/skills) |
| [gestures](https://github.com/emilkowalski/skills/tree/HEAD/skills/gestures) | Drag and swipe gestures | [emilkowalski](https://github.com/emilkowalski/skills) |

## Interface animation

| Skill | What it does | Repo |
|---|---|---|
| [animate](https://github.com/emilkowalski/skills/tree/HEAD/skills/animate) | Picks and writes the right animation | [emilkowalski](https://github.com/emilkowalski/skills) |
| [choreograph](https://github.com/emilkowalski/skills/tree/HEAD/skills/choreograph) | Sequences multi-part transitions | [emilkowalski](https://github.com/emilkowalski/skills) |
| [animation-performance](https://github.com/emilkowalski/skills/tree/HEAD/skills/animation-performance) | Keeps animation inside the frame budget | [emilkowalski](https://github.com/emilkowalski/skills) |
| [animation-vocabulary](https://github.com/emilkowalski/skills/tree/HEAD/skills/animation-vocabulary) | Names the motion you describe | [emilkowalski](https://github.com/emilkowalski/skills) |
| [find-animation-opportunities](https://github.com/emilkowalski/skills/tree/HEAD/skills/find-animation-opportunities) | Finds where motion would help | [emilkowalski](https://github.com/emilkowalski/skills) |
| [review-animations](https://github.com/emilkowalski/skills/tree/HEAD/skills/review-animations) | Reviews animations | [emilkowalski](https://github.com/emilkowalski/skills) |
| [improve-animations](https://github.com/emilkowalski/skills/tree/HEAD/skills/improve-animations) | Plans animation improvements | [emilkowalski](https://github.com/emilkowalski/skills) |
| [remove-animations](https://github.com/emilkowalski/skills/tree/HEAD/skills/remove-animations) | Removes unnecessary animation | [emilkowalski](https://github.com/emilkowalski/skills) |

## Writing and content

| Skill | What it does | Repo |
|---|---|---|
| [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing/tree/HEAD/skills/avoid-ai-writing) | Removes machine-sounding prose | [conorbronsdon](https://github.com/conorbronsdon/avoid-ai-writing) |
| [copywriting](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/copywriting) | Sales and page copy | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [headline-psychologist](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/headline-psychologist) | Headline writing | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [subject-line-psychologist](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/subject-line-psychologist) | Email subject lines | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [social-content](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/social-content) | Social media content | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [docx](https://github.com/anthropics/skills/tree/HEAD/skills/docx) | Creating and editing Word files | [anthropics](https://github.com/anthropics/skills) |

## Marketing and growth

| Skill | What it does | Repo |
|---|---|---|
| [ad-creative](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/ad-creative) | Ad copy and creative ideas | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [paid-ads](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/paid-ads) | Paid ad campaigns | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [cold-email](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/cold-email) | Cold outreach email | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [email-sequence](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/email-sequence) | Email sequences | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [lead-magnets](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/lead-magnets) | Lead magnets | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [referral-program](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/referral-program) | Referral programs | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [launch-strategy](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/launch-strategy) | Launch planning | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [pricing-strategy](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/pricing-strategy) | Pricing and packaging | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [marketing-psychology](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/marketing-psychology) | Buyer behavior principles | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [growth-engine](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/growth-engine) | Growth loops | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [viral-generator-builder](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/viral-generator-builder) | Small shareable tools | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [market-sizing-analysis](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/market-sizing-analysis) | Market sizing | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [app-store-optimization](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/app-store-optimization) | App store visibility | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [page-cro](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/page-cro) | Page conversion | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [form-cro](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/form-cro) | Form conversion | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [signup-flow-cro](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/signup-flow-cro) | Signup flow conversion | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [onboarding-cro](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/onboarding-cro) | First-run flow | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [onboarding-psychologist](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/onboarding-psychologist) | Building habits during onboarding | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |

## Search engines and AI search

| Skill | What it does | Repo |
|---|---|---|
| [seo-audit](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/seo-audit) | Site SEO audit | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [ai-seo](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/ai-seo) | Showing up in AI answers | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [programmatic-seo](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/programmatic-seo) | Many pages from a template | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [site-architecture](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/site-architecture) | Page structure and navigation | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [schema-markup](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/schema-markup) | Structured data | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [seo-keyword-strategist](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/seo-keyword-strategist) | Keyword planning | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [seo-technical](https://github.com/AgriciDaniel/claude-seo/tree/HEAD/skills/seo-technical) | Technical SEO | [AgriciDaniel](https://github.com/AgriciDaniel/claude-seo) |
| [seo-geo](https://github.com/AgriciDaniel/claude-seo/tree/HEAD/skills/seo-geo) | AI search optimization | [AgriciDaniel](https://github.com/AgriciDaniel/claude-seo) |

## Three.js and web games

| Skill | What it does | Repo |
|---|---|---|
| [threejs-fundamentals](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-fundamentals) | Scene, camera, renderer | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-animation](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-animation) | Animation and clip blending | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-asset-pipeline](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-asset-pipeline) | Shrinking and compressing models | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-loaders](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-loaders) | Loading models and textures | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-materials](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-materials) | Materials | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-textures](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-textures) | Textures | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-lighting](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-lighting) | Lights and shadows | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-geometry](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-geometry) | Geometry | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-interaction](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-interaction) | Picking and camera controls | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-postprocessing](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-postprocessing) | Post-processing effects | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-shaders](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-shaders) | Shaders | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-performance](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-performance) | Measuring and improving speed | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-react-three-fiber](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-react-three-fiber) | Three.js with React | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-game-director](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-game-director) | Routes game work to the other skills | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-gameplay-systems](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-gameplay-systems) | Gameplay systems | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-aaa-graphics-builder](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-aaa-graphics-builder) | Raises visual quality | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-aaa-vfx-builder](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-aaa-vfx-builder) | Visual effects | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-game-ui-designer](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-game-ui-designer) | Game UI | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-3d-generator](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-3d-generator) | AI-made 3D assets (needs an external service) | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-debug-profiler](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-debug-profiler) | Debugging and profiling | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-qa-release](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-qa-release) | Testing and release | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-testing](https://github.com/cesartevisual/threejs-skills/tree/HEAD/skills/threejs-testing) | Testing 3D features | [cesartevisual](https://github.com/cesartevisual/threejs-skills) |
| [threejs-accessibility](https://github.com/cesartevisual/threejs-skills/tree/HEAD/skills/threejs-accessibility) | Accessible 3D scenes | [cesartevisual](https://github.com/cesartevisual/threejs-skills) |
| [threejs-debugging](https://github.com/cesartevisual/threejs-skills/tree/HEAD/skills/threejs-debugging) | Diagnosing black screens and wrong colors | [cesartevisual](https://github.com/cesartevisual/threejs-skills) |
| [colyseus](https://github.com/colyseus/skill) | Multiplayer server (official skill) | [colyseus](https://github.com/colyseus/skill) |

## Game design and release

| Skill | What it does | Repo |
|---|---|---|
| [game-feel](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/game-feel) | Impact and motion feel | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [game-ui-ux](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/game-ui-ux) | Game menus and HUD | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [camera-systems](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/camera-systems) | Game camera | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [input-systems](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/input-systems) | Input systems | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [level-design](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/level-design) | Level design | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [procedural-gen](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/procedural-gen) | Procedural generation | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [save-systems](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/save-systems) | Saving and loading | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [audio-design](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/audio-design) | Game audio | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [performance-optimization](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/performance-optimization) | Frame rate | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [platformer](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/genres/platformer) | Jumping and running feel | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [threejs-scene-setup](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/web-engines/threejs-scene-setup) | Three.js scene setup | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [threejs-gltf-loading](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/web-engines/threejs-gltf-loading) | Three.js model loading | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [threejs-materials-lighting](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/web-engines/threejs-materials-lighting) | Three.js materials and lighting | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [steam-publish](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/workflows/steam-publish) | Publishing on Steam | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [game-accessibility-specialist](https://github.com/AlterLab-IEU/AlterLab_GameForge/tree/HEAD/skills/agents/game-accessibility-specialist) | Game accessibility | [AlterLab-IEU](https://github.com/AlterLab-IEU/AlterLab_GameForge) |
| [game-localization-manager](https://github.com/AlterLab-IEU/AlterLab_GameForge/tree/HEAD/skills/workflows/game-localization-manager) | Game localization | [AlterLab-IEU](https://github.com/AlterLab-IEU/AlterLab_GameForge) |
| [game-launch](https://github.com/AlterLab-IEU/AlterLab_GameForge/tree/HEAD/skills/workflows/game-launch) | Pre-launch preparation | [AlterLab-IEU](https://github.com/AlterLab-IEU/AlterLab_GameForge) |
| [game-playtest](https://github.com/jrejaud/claude-game-playtest-skills/tree/HEAD/plugins/game-playtest-skills/skills/game-playtest) | Playtest review from recordings | [jrejaud](https://github.com/jrejaud/claude-game-playtest-skills) |
| [web-playtest](https://github.com/jrejaud/claude-game-playtest-skills/tree/HEAD/plugins/game-playtest-skills/skills/web-playtest) | Browser playtests with real input | [jrejaud](https://github.com/jrejaud/claude-game-playtest-skills) |
| [Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | A game studio setup; we only read its checklists | [Donchitos](https://github.com/Donchitos/Claude-Code-Game-Studios) |

## Blender

| Skill | What it does | Repo |
|---|---|---|
| [asset-optimization](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/asset-optimization) | Checking and slimming models | [arjun988](https://github.com/arjun988/blender-skills) |
| [environment-artist](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/environment-artist) | Environment modeling | [arjun988](https://github.com/arjun988/blender-skills) |
| [export-pipeline](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/export-pipeline) | Export | [arjun988](https://github.com/arjun988/blender-skills) |
| [lod-pipeline](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/lod-pipeline) | Level-of-detail models | [arjun988](https://github.com/arjun988/blender-skills) |
| [stylized-style](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/stylized-style) | Stylized look | [arjun988](https://github.com/arjun988/blender-skills) |
| [texture-workflow](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/texture-workflow) | Texture workflow | [arjun988](https://github.com/arjun988/blender-skills) |
| [uv-workflow](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/uv-workflow) | UV unwrapping | [arjun988](https://github.com/arjun988/blender-skills) |
| [vegetation-artist](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/vegetation-artist) | Vegetation | [arjun988](https://github.com/arjun988/blender-skills) |

## Chart tools (TradingView)

| Skill | What it does | Repo |
|---|---|---|
| [chart-analysis](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/chart-analysis) | Reading charts | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |
| [multi-symbol-scan](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/multi-symbol-scan) | Scanning many symbols | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |
| [pine-develop](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/pine-develop) | Writing Pine scripts | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |
| [replay-practice](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/replay-practice) | Practice on past data | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |
| [strategy-report](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/strategy-report) | Strategy report | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |

## Missing sources

| Skill | Status |
|---|---|
| controlling-mobile-devices, developing-mobile-apps | Phone and tablet control. They work with [MobAI-App/mobai-marketplace](https://github.com/MobAI-App/mobai-marketplace); the files of these two skills are not visible in that repo today, original link to be added |

`sickn33/agentic-awesome-skills` is a collection. Someone else may have written a skill in it; check the `source` line at the top of the file.

## Built in

- Claude Code's own commands and skills appear when you type `/` in a chat: [Claude Code docs](https://code.claude.com/docs).
- Anthropic's example skills (documents, spreadsheets, slides, PDF, writing skills): [anthropics/skills](https://github.com/anthropics/skills).
- For the GPT side: [openai/skills](https://github.com/openai/skills). How to connect it: [chapter 16](16-connecting-gpt.md).
- This repo's own skills: [templates/en/skills/](../templates/en/skills/).
