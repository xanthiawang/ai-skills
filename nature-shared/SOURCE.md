# 来源

- 上游：https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-shared
- 提交：efcd39d975ef7db817c9513e91ea83f6556739eb
- 引入日期：2026-11-29（Zixin 要求补投稿 Nature 系期刊的写作、投稿材料包与模拟审稿，Claude、Codex、Gemini 都装）
- 许可：Apache License 2.0，见本目录 LICENSE；上游仓库无 NOTICE 文件
- 改动：去掉了上游的 tests/ 目录，其余文件原样未改
- 依赖：nature-writing 与 nature-reviewer 通过 ../nature-shared/ 读取共享文件，三个目录需并列安装
- 引入前审查：静态扫描无联网、无凭据读取、无自启动钩子、无隐藏字符与提示注入；唯一脚本 nature-shared/scripts/check_consistency.py 只用 Python 标准库做本地文本检查；未启用上游 README 建议的会话启动自动更新钩子
- 本地补充（2026-11-29）：新增 journal-formats/nature-human-behaviour.md 与 journal-formats/nature-computational-science.md，内容只取自两刊官网公开页面，核对日期 2026-11-29；manifest.yaml 增加对应的两条按需读取项。这两份文件不属于上游。
