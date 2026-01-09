#!/bin/bash

# 检查参数
if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <path_to_sql_file>"
    exit 1
fi

SQL_FILE="$1"
MMD_FILE="output.mmd"
PDF_FILE="output.pdf"
SVG_FILE="output.svg"

# 1. 检查并安装依赖
if [ ! -d "node_modules" ]; then
    echo "📦 检测到依赖未安装，正在执行 npm install..."
    npm install
    if [ $? -ne 0 ]; then
        echo "❌ npm install 失败，请检查网络或 Node 环境。"
        exit 1
    fi
fi

# 2. 使用 Python 解析 SQL 并生成 Mermaid 代码
echo "🔍 正在解析 SQL 文件: $SQL_FILE ..."
python3 parser.py "$SQL_FILE" > "$MMD_FILE"
if [ $? -ne 0 ]; then
    echo "❌ 解析失败，请检查 Python 脚本或 SQL 文件格式。"
    exit 1
fi
echo "✅ Mermaid 定义文件已生成: $MMD_FILE"

# 3. 生成 SVG (矢量图，推荐)
echo "🖼️  正在生成 SVG (矢量版)..."
npx mmdc -i "$MMD_FILE" -o "$SVG_FILE" -c mermaid-config.json -p puppeteer-config.json
if [ $? -eq 0 ]; then
    echo "✅ PDF 生成成功: $SVG_FILE"
else
    echo "⚠️  PDF 生成失败"
fi

# 4. 生成 PDF
echo "📄 正在生成 PDF..."
npx mmdc -i "$MMD_FILE" -o "$PDF_FILE" -c mermaid-config.json -p puppeteer-config.json
if [ $? -eq 0 ]; then
    echo "✅ PDF 生成成功: $PDF_FILE"
else
    echo "⚠️  PDF 生成失败"
fi

echo "🎉 所有任务完成！"
echo "请查看生成的 output.pdf 和 output.svg"
