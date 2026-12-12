# 预习作业 Skill 迭代

刘顺文 · 20262819 ｜ Linux 原理与实践

从 Ubuntu 安装和命令练习出发，追踪第三至九周七份报告如何改变 linux-weekly-homework。按附件的版本顺序阅读，每行的反馈进入下一版。原仓库的上传历史保留，本目录的提交时间为重新归档时间。

[手工作业](handmade/homework1.md) · [手写反思](handmade/reflection.md) · [总结 PDF](report/final-analysis.pdf) · [分析正文](report/final-analysis.md)

|版本|原版本|周次与主题|初稿 / 定稿|反馈|原提交|
|---|---|---|---|---|---|
|[v1](skill/v1/skill.md) · [设计](skill/v1/changelog.md)|1.0.0|第三周 · mykernel 轮转|[初稿](output/v1/generated.md) / [定稿](output/v1/human-edited.md)|[第1轮](feedback/v1-to-v2.md)|[e595330](https://github.com/Keysevenlsw/Linux-study/commit/e595330)|
|[v2](skill/v2/skill.md) · [设计](skill/v2/changelog.md)|1.0.1|第四周 · 内核启动|[初稿](output/v2/generated.md) / [定稿](output/v2/human-edited.md)|[第2轮](feedback/v2-to-v3.md)|[3e8cf34](https://github.com/Keysevenlsw/Linux-study/commit/3e8cf34)|
|[v3](skill/v3/skill.md) · [设计](skill/v3/changelog.md)|1.1.0|第五周 · 两种 write 调用|[初稿](output/v3/generated.md) / [定稿](output/v3/human-edited.md)|[第3轮](feedback/v3-to-v4.md)|[14bdf2d](https://github.com/Keysevenlsw/Linux-study/commit/14bdf2d)|
|[v4](skill/v4/skill.md) · [设计](skill/v4/changelog.md)|1.2.0|第六周 · 系统调用入口|[初稿](output/v4/generated.md) / [定稿](output/v4/human-edited.md)|[第4轮](feedback/v4-to-v5.md)|[55980c7](https://github.com/Keysevenlsw/Linux-study/commit/55980c7)|
|[v5](skill/v5/skill.md) · [设计](skill/v5/changelog.md)|1.3.0|第七周 · 进程创建|[初稿](output/v5/generated.md) / [定稿](output/v5/human-edited.md)|[第5轮](feedback/v5-to-v6.md)|[a77b15e](https://github.com/Keysevenlsw/Linux-study/commit/a77b15e)|
|[v6](skill/v6/skill.md) · [设计](skill/v6/changelog.md)|1.4.0|第八周 · ELF 装载|[初稿](output/v6/generated.md) / [定稿](output/v6/human-edited.md)|[第6轮](feedback/v6-to-v7.md)|[34aebaa](https://github.com/Keysevenlsw/Linux-study/commit/34aebaa)|
|[v7](skill/v7/skill.md) · [设计](skill/v7/changelog.md)|1.5.0|第九周 · 调度与切换|[初稿](output/v7/generated.md) / [定稿](output/v7/human-edited.md)|[第7轮](feedback/v7-to-v8.md)|[e86fab7](https://github.com/Keysevenlsw/Linux-study/commit/e86fab7)|

课程终版为 v7。第七轮的改进另见 [v1.6.0](feedback/v8/source/CHANGELOG.md)，原提交 ddf7b9b。第九周报告于 11 月 21 日生成，升级于 12 月 7 日补做。后续版本仍在原仓库的 Skill更新迭代 中。

初稿由每周首次写入 Markdown 的本地记录恢复，统一换行和文末空行。定稿来自课程文件夹。方括号批注和反馈为本次结合历史资料补写，未将归档日期当作原开发日期。第 5 至 9 周正文无差异，未推定存在人工改写。

## 如何复用

将 skill/v7/source 整个目录复制为 ~/.codex/skills/linux-weekly-homework，已有安装先备份。skill.md 供阅读，source/SKILL.md 和同级资源供运行。其他电脑需调整原版课程路径，并按入口说明配置导出依赖。

在课程目录打开 Codex，提供题目、阅读范围和实验记录，输入「使用 $linux-weekly-homework 完成第九周预习。先核对本周题目和教材范围，实验每次只给一步，等我发截图再继续。先交 Markdown。」核对后再要求导出 PDF。

## 复核

在本目录执行以下命令。首条检查作业及术语，第二条对比首末版规则，第三条显示各阶段提交。

```bash
python verify.py
git diff skill-v1:预习作业-skill迭代/skill/v1/source/SKILL.md skill-v7:预习作业-skill迭代/skill/v7/source/SKILL.md
git log --oneline --decorate -- .
```


[查看 Git 差异图、入口逐行对比与实验结果](report/evolution.md) · [自检变体](experiments/preview-check/SKILL.md)
