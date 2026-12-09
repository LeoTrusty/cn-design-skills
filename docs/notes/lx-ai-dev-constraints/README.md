# lx-ai-dev 二次开发约束清单（防偏离 cn-ai-dev）

> **tier:** unmanaged（笔记 / 二次开发产品设计约束；**非** standing / protocol；默认不进做事 R0）  
> **kind:** 设计笔记 · 消费合同草案  
> **用途:** 约束「基于已安装 `cn-ai-dev` 积木、以裸 skill 名驱动」的二次开发产物（如 `./lx-ai-dev`），防止长出第二套内核或抢外域。  
> **不是:** 可安装产品正文、claim 真源、实际脚手架落盘。理念真源仍链 `packs/cn-ai-dev`。  
> **记录日:** 2026-12-10  
> **姊妹笔记:** [../lx-ai-dev-periphery/](../lx-ai-dev-periphery/)（缺口与骨架草案）

## 一句话

**lx = 插座；`cn-ai-dev-*` = 合同与执行环。**  
二次开发只加固定落盘、机检、宿主入口与瘦壳；执行靠 invoke 裸 skill 名；禁复制 skill 长文、禁默认 auto-ship、禁假 product/FE/BE。

## 本目录怎么读

| 优先级 | 文件 | 约束什么 |
|--------|------|----------|
| **P0** | [DESIGN-INVARIANTS.md](./DESIGN-INVARIANTS.md) | 硬规矩（可否决） |
| **P0** | [OWNERSHIP.md](./OWNERSHIP.md) | lx 拥有 / 必须消费 / 必须链出 |
| **P0** | [SKILL-INVOCATION.md](./SKILL-INVOCATION.md) | 如何用裸 skill 名驱动 |
| **P0** | [ARTIFACT-CONTRACT.md](./ARTIFACT-CONTRACT.md) | `.lx/<change-id>/` 落盘与不可砍字段 |
| **P0** | [FORBIDDEN.md](./FORBIDDEN.md) | 禁改清单 / Forbidden overlay |
| **P1** | [design-doc-review.overlay.md](./design-doc-review.overlay.md) | 审「lx 产品设计文」的闸 |
| **P1** | [COMPAT.md](./COMPAT.md) | 上游钉扎与服从关系 |
| **P1** | [acceptance-evals.md](./acceptance-evals.md) | 偏离陷阱用例 |
| **P2** | [architecture.md](./architecture.md) | 薄关系图；不写域百科 |

## 仓内真源（链，不双写）

| 意图 | 去哪 |
|------|------|
| 人少介入机制 | [`packs/cn-ai-dev/docs/philosophy.md`](../../../packs/cn-ai-dev/docs/philosophy.md) |
| pack 归属 | [`packs/cn-ai-dev/meta/OWNERSHIP.pack.md`](../../../packs/cn-ai-dev/meta/OWNERSHIP.pack.md) |
| pack 定稿审闸 | [`packs/cn-ai-dev/meta/design-doc-review.overlay.md`](../../../packs/cn-ai-dev/meta/design-doc-review.overlay.md) |
| 落地 P0–P3 | [`packs/cn-ai-dev/docs/landing-roadmap.md`](../../../packs/cn-ai-dev/docs/landing-roadmap.md) |
| 读写点 / citation | [`docs/design/cn-ai-dev-dev-flow-provenance.md`](../../design/cn-ai-dev-dev-flow-provenance.md) |
| 骨架草案 | [`../lx-ai-dev-periphery/scaffold-draft.md`](../lx-ai-dev-periphery/scaffold-draft.md) |

## 负空间（硬）

- **不**登进 `docs/MAP.md` beachhead；做事 R0 不灌本目录。  
- **不**升格 protocol / standing，除非过升格四条件 + 人闸。  
- **不**在本目录假装已创建 `./lx-ai-dev` 脚手架。  
- 学到可蒸馏 claim → `cn-skill-distill` 落到归属面；勿把笔记当真源。
