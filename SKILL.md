---
name: economic-journal-io-radar
description: "Produce alternating economics and UTD24 management literature radars focused on IO, platforms, AI, traditional equilibrium games and classical empirical designs. Economics covers eight journals plus selective NBER; management screens all UTD24 and retains at most 30 papers. Includes complete Chinese abstracts, rich plain-language explanations, selective environmental coverage, cross-track deduplication."
---

# Economics and Management Research Radar

## Select the research track

2026-12-02用户明确重置轮换：2026-11-30已手动跑经济学，2026-12-07管理学，2026-12-14经济学，之后交替。仅用于未来排期，不改历史报告。


Support economics and management reports. Honor an explicit manual track; the management test on 2026-10-25 must not change the schedule. For scheduled runs, use Asia/Shanghai's run date and `scripts/select_track.py --date YYYY-MM-DD`: economics anchor Monday 2026-11-30, management 2026-12-07, economics 2026-12-14, alternating thereafter by calendar week even if a run is missed. Run only one track per scheduled week.

Management mode reads [references/management.md](references/management.md) completely and replaces economics-only journal/NBER discovery with all UTD24 journals. The workflow below is the economics mode; shared abstract, deduplication, rating and writing rules apply to both. Both tracks retain the full Chinese abstract and a richer `直白解释` paragraph as their two substantive reading fields; omit a separate `研究评价` paragraph. Follow the explanation guidance in `references/output-spec.md`. Both report headers contain only the run window and discovery/screening line, not process explanations.

For future management reports, apply the 2026-12-05 management-specific topic and method priorities in `management.md`: traditional equilibrium games first, classical quasi-experiments next, experiments eligible, ML eligible for substantive core economic findings, and causal-forest/advanced-estimator-led work excluded. Prioritize OM, IS, economics/IO and platforms; exclude sales-manager incentive and sales-personnel management papers. These overrides do not change economics screening or historical reports.

Produce the weekly eight-journal radar plus NBER working papers. Read
[references/configuration.md](references/configuration.md) for output paths and optional local overrides.
Treat older WorkBuddy material only as history and visual reference; do not invoke or inherit its search logic.

Research priority: IO, platforms, algorithmic pricing/collusion, and substantive AI intersections come first. AI and supply chains qualify when AI changes strategic interaction, information, contracts, market structure, or firm behavior; conventional supply/production networks are lower priority, not a coequal primary track. Optimization/operations algorithms and transport-led research are normally excluded. Apply the explicit relevance caps in `references/scoring.md`, including when such papers contain game theory or causal econometrics.

两类速览最新优先级：信息设计（信息披露、贝叶斯说服、信号与平台信息控制）、行为IO（有限注意、损失厌恶、参考依赖等如何影响企业策略与竞争）、消费者搜索（搜索成本/顺序、考虑集、排序推荐与需求）为最高议题优先级；契约设计为次一级。AI、平台等既有核心方向继续覆盖，传统博弈和经典实证的方法偏好保持。

## Required workflow

1. Read [references/sources.md](references/sources.md) and [references/output-spec.md](references/output-spec.md) completely.
2. Read every existing economics and management digest, their cumulative records, and configured additional research history before drafting. Build a cross-track, cross-version historical set before screening, not afterward. Economics has no paper-count cap; relevance comes before recency in both tracks.
   - When a laureate roster is configured, read it each run and extract the names from its overview table. Allow initials, omitted middle initials, accents, and name variants; verify identity rather than matching a surname alone.
3. Create a temporary candidate manifest with `scripts/collect_candidates.py`:
   - use `--lookback 120 --openalex` for the first Codex migration run;
   - use `--lookback 45 --openalex` afterward;
   - keep the manifest temporary. Do not leave JSON or CSV files in the output directory.
4. For every journal, open its official current/online-first page and at least one independent structured channel. Compare candidate sets and investigate differences. Search snippets, social posts, WeChat, and Xiaohongshu are discovery leads only.
   - Add a laureate-author omission check within the configured journals and 45-day window. Pay particular attention to Jean Tirole, Philippe Aghion, Daron Acemoglu, and other listed laureates publishing relevant work. Check official publication pages and exact-author journal searches, including non-first authors. Author pages are discovery channels; verify journal publication. Laureate status is not an inclusion or score bonus.
   - Screen standalone environmental economics in all five general-interest Top 5 journals: AER, JPE, QJE, Econometrica, and ReStud (Review of Economic Studies). Screen environmental intersections with IO, supply chains, and platforms in all eight journals. ReStud is newly added for environmental coverage; do not expand its non-environmental coverage by default. Use climate, pollution, emissions, carbon pricing, energy transition, environmental regulation, green innovation, conservation, adaptation, and resource-economics searches as omission checks, not automatic inclusion filters. On the first expanded run, apply the existing 45-day window to the newly eligible topics, without changing historical reports.
   - Read [references/nber-rss.md](references/nber-rss.md) for the NBER window, selective two-route admission, cross-version deduplication, and publisher RSS checks. Retain direct topic matches or concrete IO/game-theory/consumer-demand method or perspective contributions, including useful insights from other policy domains. Prefer four/five stars; selected three-star NBER papers require explicit contribution evidence. Generic keyword overlap or "could be transferred" language is insufficient. Do not fill the observation section with rejects.
5. Open the official DOI or article page for every retained paper. Confirm title, authors, first-online date, publication status, and abstract before writing. If the official page is inaccessible, require DOI metadata plus another structured source and disclose the limitation.
6. Read [references/scoring.md](references/scoring.md) and use scoring v2: topic 35, method 45, anchor 10, extension 10. Prioritize game-theoretic models, structural IO, and credible causal designs such as DID, RD/RDD, DDD, IV, and RCT. Verify the actual model/identification, not a method keyword. Apply the topic/method gates with `scripts/score_paper.py`; incidental oligopoly/pricing in a monetary or macro paper cannot earn four/five stars. State concrete reasons and do not fill a quota. New reports use v2; leave historic scores intact.
7. Write or update the same-day Markdown file using the output specification. Never create a revision-suffixed duplicate.
   - Apply the user-requested `anti-defensive-writing` skill as a final writing pass when installed (read its SKILL.md). Focus on the plain explanation, rating/admission rationale, and necessary notes: state the actual finding and reading value directly, remove repeated hedging and hypothetical-objection disclaimers, and state real scope conditions once where needed. Preserve every source-abstract sentence, number, uncertainty and qualification in the full Chinese translation; style cleanup must not shorten the abstract or strengthen claims. The portable fallback is the writing-pass guidance in `references/output-spec.md`.
8. Run `scripts/audit_digest.py <absolute-markdown-path>` and fix all reported errors before completion.
9. Do not download papers or create PDF folders, manifests, or download-status markers. Read publicly accessible article text when evidence requires it; do not retain PDF binaries. The user downloads papers manually.
10. Follow [references/execution.md](references/execution.md) and run `scripts/audit_run.py --state <run-state.json>` before final delivery. A format-only pass or a checkpoint is not completion.

## Non-negotiable rules

- First official online appearance counts as new. Later assignment to a volume or issue updates metadata but is not a new paper.
- Deduplicate by normalized DOI first, then normalized title plus first author. Preserve the cumulative historical list.
- For primary IO/platform/AI directions, main sections contain 3–5 star papers after v2 gates. Conventional supply/network papers lacking a direct core mechanism have topic <=23 (at most three stars), and enter only for specific transferable research value. Optimization/transport-led papers have topic <=17 (at most two stars), default exclusion, with rare optional observation only for direct reusable content. These caps also apply to AI-branded versions of the same non-strategic problems. Environmental economics stays secondary: retain only closely relevant four/five-star papers (final>=70, environmental topic>=31/35, method>=28/45); exclude lower-rated environmental records from main/observation. An environmental label cannot override optimization/transport exclusions. Never inflate scores or fill a quota.
- Append `（环境）` to each title retained through the environmental track, whether standalone environmental research or a close intersection with IO/supply chains/platforms. Preserve the environmental marker in cumulative records. An energy-sector setting alone does not qualify: environment must be central to the question, mechanism, policy, or outcome. Use the same four-dimensional scoring, full abstract and explanation rules, subject to the stricter environmental inclusion threshold above.
- Use exactly one `Abstract：` field. It must be a complete Chinese rendering of the author's full abstract, covering every source sentence in the original order. Translate sentence by sentence faithfully, but use natural Chinese and explain or idiomatically render field-specific terms when a literal translation would be confusing. Do not include an English excerpt or a second abstract summary. A paywalled article normally still has a public abstract: if the publisher page is blocked, search DOI metadata, Crossref, an author manuscript, an institutional repository, RePEc, SSRN, and an exact-title web search before writing `Abstract：摘要暂缺`. Never reconstruct missing abstract content from a title or a secondary summary.
- Put `官方来源` as the final field of every paper entry, after the richer plain-language explanation. Preserve citation metadata, ratings.
- In each retained paper's author list, bold only the names matching the supplied laureate roster. Keep the other author names in normal text, so the emphasis is visible. Do not add a Nobel label, award year, special section, or explanatory badge. See the heading format in `references/output-spec.md`.
- Internally account for all eight journals and NBER, channel differences, unresolved candidates, and continuation checkpoints. Keep these in existing task notes/working data rather than a user-facing report. After the papers, retain only useful optional observations and the cumulative inclusion list for deduplication. Omit coverage tables, counts, exclusion/download-failure lists and generic completion summaries; do not replace them with another user-facing audit file. A material uncertainty affecting a retained claim needs only a short local note. Search completeness requirements still apply even though the process is not narrated.
- If two channels disagree and the conflict cannot be resolved, mark the item pending verification instead of guessing.
- Do not download papers or output download-status markers. Removing local PDFs does not remove DOI/title history.
