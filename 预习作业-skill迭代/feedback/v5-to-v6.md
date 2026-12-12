# 第七周 · 进程创建

[初稿](../output/v5/generated.md) · [定稿与批注](../output/v5/human-edited.md)

以下根据周作业与升级日志复盘，非当时对话逐字稿。

**问题**　dup_task_struct 的断点落在 copy_process 调用行，orig 不可见。

**反馈**　先检查当前栈帧与指令，再决定是否 finish。参数被优化时记录可核对的返回值与父子关系。

**验收场景**　保留 orig 读取失败。此处 finish 可能退出整个 copy_process，不能写成只退出内部函数。
