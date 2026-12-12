# Linux 操作系统安装与基础学习报告

| 项目 | 内容 |
| --- | --- |
| 课程名称 | Linux 课程 |
| 姓名 | 刘顺文 |
| 学号 | 20262819 |
| 实验日期 | 2026-09-21 |
| 实验环境 | 宿主机：Win11；VirtualBox：7.2.18；Ubuntu：26.04 |

## 一、学习目的

通过在 VirtualBox 虚拟机中安装 Ubuntu，了解 Linux 操作系统的安装和基本使用方式；学习通过帮助文档、命令示例和结果对比掌握 Linux 命令的方法

## 二、Ubuntu 安装与运行

参考“基于 VirtualBox 虚拟机安装 Ubuntu 图文教程”，从官方网站选择较新的稳定版本，完成虚拟机创建、资源分配、Ubuntu 安装和首次登录

![image-20260921084439090](assets/01.png)

![image-20260921084446975](assets/02.png)

![image-20260921084457514](assets/03.png)

![image-20260921084505519](assets/04.png)

![image-20260921090331454](assets/05.png)

## 三、Linux 命令学习方法

根据“别出心裁的 Linux 命令学习法”，采用“明确任务—查阅帮助—动手实践—比较结果”的方式学习命令。重点理解命令、选项与参数之间的关系，使用 `man`、`--help`、`man -k` 等方式获取帮助，并参考文中的示例学习思路，通过修改选项和操作对象观察结果变化。

#### 1. 理解命令、选项和参数

~~~
mkdir -p ~/linux-study
cd ~/linux-study
touch visible.txt .hidden.txt
ls
ls -a
ls -l
ls -al
~~~

![image-20260921090540533](assets/06.png)

#### 2. 学习查阅帮助文档

~~~
ls --help
man ls
man man
whatis ls
man -k directory
~~~

![image-20260921090646061](assets/07.png)

#### 3. 区分“查找文件”和“查找文件内容”

~~~
cd ~/linux-study
mkdir -p notes
printf 'Hello Linux\nLinux command practice\nHello Ubuntu\n' > notes/study.txt
find . -name "*.txt"
find . -type d
grep -n "Linux" notes/study.txt
grep -ni "linux" notes/study.txt
~~~

![image-20260921090809603](assets/08.png)

#### 4. 查找命令位置，组合命令进行筛选

~~~
which ls
whereis ls
man -k directory | grep -i create
~~~

![image-20260921090850167](assets/09.png)
