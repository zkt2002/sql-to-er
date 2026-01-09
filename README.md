# SQL to ER 图生成工具

这是一个简单的工具，用于将 PostgreSQL 的 `.sql` 文件转换为 Mermaid 格式的 ER 关系图，并自动导出为 **PDF** 和 **SVG** 格式。

## 🌟 特性

- **自动解析**：自动提取 `CREATE TABLE` 和列信息。
- **智能关联**：根据 `fk_` 前缀自动推断外键关系。
- **性能优化**：自动过滤非关键字段（仅保留 ID 和外键），防止图表过大。
- **配置调优**：内置 Mermaid 大图渲染配置，解决 "Maximum text size exceeded" 问题。

## 🚀 快速开始

### 1. 依赖准备
确保您的系统已安装：
- **Python 3**
- **Node.js** & **npm**

### 2. 使用方法

将您的 SQL 文件准备好，然后在终端运行 `run.sh` 脚本：

```bash
# 给予执行权限 (仅需一次)
chmod +x run.sh

# 运行脚本
./run.sh /path/to/your/file.sql
```

例如：
```bash
./run.sh ../public.sql
```

### 3. 查看结果
运行完成后，当前目录下会生成：
- `output.pdf`：高清矢量 PDF，支持无限放大。
- `output.svg`：矢量 SVG 图片，适合网页嵌入或浏览器查看。
- `output.mmd`：Mermaid 源码文件。

## 📁 文件说明
- `parser.py`: Python 解析脚本。
- `mermaid-config.json`: 增加 Mermaid 内存/文本上限的配置文件。
- `run.sh`: 一键运行脚本。
