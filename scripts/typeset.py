#!/usr/bin/env python3
"""排版：Markdown -> HTML预览（浅色、手机可读）。用法: typeset.py 输入.md 输出.html"""
import sys,re,html
src=open(sys.argv[1],encoding='utf-8').read()
out=[]
for block in src.split('\n\n'):
    b=block.strip()
    if not b: continue
    if b.startswith('# '): out.append(f'<h1>{html.escape(b[2:])}</h1>')
    elif b.startswith('## '): out.append(f'<h2>{html.escape(b[3:])}</h2>')
    elif b.startswith('!['):
        m=re.match(r'!\[([^\]]*)\]\(([^)]+)\)', b); out.append(f'<img src="{html.escape(m.group(2))}" alt="{html.escape(m.group(1))}" style="max-width:100%;border-radius:12px;margin:8px 0 16px">')
    elif b.startswith('> '): out.append(f'<blockquote>{html.escape(b[2:])}</blockquote>')
    else:
        p=html.escape(b).replace('\n','<br>')
        p=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',p)
        out.append(f'<p>{p}</p>')
doc='''<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>文章排版预览</title><style>
body{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:#f7f9fc;color:#1a1a1a;margin:0;padding:24px 16px}
main{max-width:680px;margin:0 auto;background:#fff;border-radius:16px;padding:32px 28px;box-shadow:0 2px 16px rgba(0,0,0,.06)}
h1{font-size:26px;line-height:1.4;margin:0 0 20px}
h2{font-size:19px;margin:28px 0 10px;color:#0b5cad}
p{font-size:16px;line-height:1.85;margin:0 0 14px}
blockquote{border-left:4px solid #f59e0b;background:#fff8ec;margin:16px 0;padding:12px 16px;font-size:16px;line-height:1.8}
strong{color:#d97706}
footer{color:#888;font-size:13px;margin-top:28px;border-top:1px solid #eee;padding-top:14px}
</style></head><body><main>'''+'\n'.join(out)+'<footer>翻生東 @RebornDong · 文章创作技能 v1 排版预览</footer></main></body></html>'
open(sys.argv[2],'w',encoding='utf-8').write(doc)
print('排版完成:',sys.argv[2],len(doc),'字节')
