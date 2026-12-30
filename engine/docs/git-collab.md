# Git 并行协作 Runbook（个人项目最简机制）

单人项目、多 agent 会话同仓并行。目标：**并行改、提交、推送互不覆盖；冲突可自动重放或手工裁定；任何一步失败都不丢工作。**

硬性约束见 `AGENTS.md`「Git 协作」段；本文件是操作细节，冲突时以 `AGENTS.md` 为准。

## 1. 会话隔离（先决条件）

- 主工作区留在 `main`，只作集成与本地检出，不在上面直接改业务。
- 每个会话在独立 worktree + 独立分支：

```bash
git worktree add .worktrees/<session> -b task/<slug>
cd .worktrees/<session>
```

- `.worktrees/` 已在 `.gitignore`，不入库。
- 只 `git add` 自己改动的路径，**禁用 `git add .`**（避免把他人未完成的暂存一并提交）。
- 共享热点：`engine/run_log/ledger.jsonl` 用 `engine/tools/ledger_merge.py` 缝合；`data/processed/**`、`content/**` 按主题目录分片，禁止整目录覆写。（`engine/fact_cards|vocabulary/**` 已于 v3.1 平台化重建移除，不再作为分片目录。）

## 2. 一条命令同步

```bash
git sync
```

`.githooks/sync` 固定执行：

1. `git fetch origin`
2. 备份当前 HEAD → `refs/sync-backup/<branch>/<时间戳>`
3. `git rebase --autostash origin/main`（脏工作区自动暂存并在变基后恢复；rerere 自动重放历史解法并自动暂存）
4. `python -m engine verify`（不过就停，绝不推送）
5. `git push origin <branch>`（被拒则抓取远端同名分支、重放本地提交后重试）
6. 集成远端 main：`git push origin HEAD:main`；被拒则重新变基并重试（默认 3 次）

可选环境变量：`SYNC_SKIP_MAIN=1`（只推分支）、`SYNC_RETRY=<n>`、`SYNC_VERIFY="<cmd>"`、`SYNC_REMOTE=<name>`。

主工作区的 `main` 更新：

```bash
git pull --rebase --autostash   # 或 git fetch origin && git merge --ff-only origin/main
```

## 3. 冲突处理

- **重复冲突**：`rerere.enabled=true` + `rerere.autoupdate=true` 自动按历史解法重放并暂存。
- **新冲突**：`merge.conflictstyle=zdiff3` 标记三方差异，手工裁定后：

```bash
git add <已解决路径>
git rebase --continue
```

- **整体放弃本次同步**：

```bash
git rebase --abort     # --autostash 的暂存会自动恢复；备份 ref 仍在
```

- 红线：禁 `--force` / `push --force` / `reset --hard` / 删除 `main` / 覆盖或回退他人提交（服务端亦禁 force-push）。

## 4. 数据完整性

- 每次变基前的备份 ref：`refs/sync-backup/<branch>/<时间戳>`。
- 找回某次同步前的工作：

```bash
git for-each-ref --format='%(refname) %(objectname:short)' refs/sync-backup/
git reset --hard refs/sync-backup/<branch>/<时间戳>   # 慎用，先确认
```

- 清理过期备份（按需手动）：

```bash
git for-each-ref --format='%(refname)' refs/sync-backup/ | while read r; do git update-ref -d "$r"; done
```

- 门禁双保险：`.githooks/pre-commit` 与 `.githooks/pre-push` 均执行 `python -m engine verify`，非 0 阻断。

## 5. 典型时序

```
会话 A（task/a）            会话 B（task/b）
改文件、commit              改文件、commit
git sync                    git sync
  rebase origin/main          rebase origin/main
  verify                      verify
  push task/a                 push task/b
  push HEAD:main ✅           push HEAD:main ❌（A 已前进）
                              → fetch + rebase + verify + 重试 ✅
```

分支内容相同的历史最终都进 `origin/main`；任何会话失败，其分支已安全推送到远端，重跑即可。
