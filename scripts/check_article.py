#!/usr/bin/env python3
"""文章质检：结构、AI味词、段落、结尾问题。用法: check_article.py 文件.md"""
import sys,re,os
t=open(sys.argv[1],encoding='utf-8').read()
issues=[];warns=[]
lines=[l for l in t.splitlines() if l.strip()]
if not lines or not lines[0].startswith('# '): issues.append('缺一级标题')
heads=[l for l in lines if l.startswith('## ')]
if len(heads)<3: issues.append(f'小标题只有{len(heads)}个，至少3个')
ai_words=['我的判断是','综上所述','值得注意的是','不难发现','总而言之','在当今','随着科技的发展','赋能','闭环','抓手']
for w in ai_words:
    if w in t: issues.append(f'AI味词: {w}')
paras=[p for p in t.split('\n\n') if p.strip() and not p.startswith('#')]
long=[p for p in paras if len(p)>220]
if long: warns.append(f'{len(long)}段超过220字，建议拆分')
if '？' not in lines[-1] and '?' not in lines[-1]: warns.append('结尾没有站队问题')

# 原创关/配图关: 引用须注明来源, 必须有配图且文件存在 (v1.1 补, 此前漏检)
if not re.search(r'(数据来源|来源[:：]|引用原帖)', t): issues.append('缺来源标注(原创关)')
imgs=re.findall(r'!\[[^\]]*\]\(([^)]+)\)', t)
if not imgs: issues.append('缺配图(配图关)')
for im in imgs:
    if not im.startswith('http') and not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), im)):
        issues.append(f'配图文件不存在: {im}')
first_para=next((p for p in paras if not p.startswith('![')), '')
if not re.search(r'\d', first_para): issues.append('第一段无具体数字/爆点')

chars=len(re.sub(r'\s','',t))
print(f'字数(去空白): {chars} | 小标题: {len(heads)} | 段落: {len(paras)}')
for i in issues: print('硬伤:',i)
for w in warns: print('提醒:',w)
print('结论:', '不合格' if issues else '合格')
sys.exit(1 if issues else 0)
