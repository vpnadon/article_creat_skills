#!/bin/bash
set -u
cd "$(dirname "$0")/.."
echo "== 测试1 合格示例稿质检 =="
python3 scripts/check_article.py examples/实操教程示例.md || echo "(示例配图不在仓库内时此项会报缺配图，属预期)"
echo "== 测试2 不合格稿拦截 =="
printf '没有标题\n\n我的判断是，综上所述赋能闭环。\n' > /tmp/bad_article.md
python3 scripts/check_article.py /tmp/bad_article.md; echo "退出码=$? (1为正确拦截)"
echo "== 测试3 排版生成 =="
python3 scripts/typeset.py examples/实操教程示例.md /tmp/preview.html && ls -la /tmp/preview.html
