from pathlib import Path as P
import argparse,html,json,re
from html.parser import HTMLParser
from collections import Counter
from urllib.parse import urlsplit
class Inspect(HTMLParser):
 def __init__(self,s):
  super().__init__();self.tags=Counter();self.ids=set();self.refs=set();self.anims=Counter();self.feed(s)
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  self.tags[t]+=1
  self.tags['background-image']+=str(a.get('style','')).lower().count('background-image')
  if t in ('animate','animatetransform','animatemotion','set'):
   self.anims[(t,a.get('attributename',''),a.get('type',''),a.get('begin',''))]+=1
   self.refs.update(re.findall(r'([\w-]+)\.(?:click|begin|end)',a.get('begin') or ''))
  for v in a.values():self.refs.update(re.findall(r'url\(\s*#([\w-]+)',v or ''))
  for k in ['href','xlink:href']:
   if (a.get(k) or '').startswith('#'):self.refs.add(a[k][1:])
def read(p):return P(p).read_text(encoding='utf-8-sig')
def diff(files):
 a,b=[Inspect(read(f)) for f in files]
 for t in 'svg image foreignobject background-image animate animatetransform animatemotion set'.split():print(t,a.tags[t],'->',b.tags[t])
 print('消失的 ID 数',len(a.ids-b.ids),'回传悬空引用数',len(b.refs-b.ids))
 print('减少或改写的动画',sum((a.anims-b.anims).values()))
 for k,v in (a.anims-b.anims).most_common(6):print(k[0],v)
def build(files,out,urls):
 d=P(out);d.mkdir(parents=True,exist_ok=True)
 mapping=json.loads(read(urls)) if urls else {}
 def sub(m):
  key=m[1];u=mapping.get(key,'')
  if not u.startswith('https://') or not urlsplit(u).hostname or re.search(r"""[\s<>"'\\]""",u):raise ValueError('需要有效的 HTTPS 原始图片地址 '+key)
  return html.escape(u)
 data={}
 for f in files:
  name=P(f).stem
  if name in data or name=='全部':raise ValueError('片段文件名请勿重复或使用“全部”')
  v=re.sub(r'\{\{(\w+)\}\}',sub,read(f)).strip()
  if re.search(r'<(?:script|style|html|iframe)\b|\son\w+\s*=|javascript:',v,re.I):raise ValueError('仅输入可信、无脚本的 HTML 片段')
  data[name]=v
 data={'全部':'\n'.join(data.values()),**data}
 for n,v in data.items():(d/(n+'.txt')).write_text(v,encoding='utf8')
 code=json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')
 page='''<!doctype html><meta charset=utf-8><meta name="viewport" content="width=device-width,initial-scale=1"><title>135 源码与预览</title><body style="margin:20px auto;max-width:500px;padding:12px;color:#173349;background:#faf5ec;font:16px/1.65 sans-serif"><h2>互动推文 · 135 源码</h2>复制后粘贴到 HTML 源码模式。<p id="nav"></p><b id="msg"></b><textarea readonly style="width:100%;height:50px"></textarea><main></main><script>const cards='''+code+''';let t=document.querySelector('textarea'),m=document.querySelector('main');t.value=m.innerHTML=cards['全部'];for(let [n,v] of Object.entries(cards)){let b=document.createElement('button');b.style='padding:12px;background:#14334b;color:white;margin:4px;border:none';b.textContent='复制 '+n;b.onclick=()=>{t.value=v;t.select();msg.textContent=document.execCommand('copy')?'已复制 '+n:'请按 Ctrl+C';m.innerHTML=v};document.querySelector('#nav').append(b)}</script>'''
 (d/'复制与预览.html').write_text(page,encoding='utf8')
if __name__=='__main__':
 a=argparse.ArgumentParser();cmd=a.add_subparsers(dest='action',required=True)
 c=cmd.add_parser('build');c.add_argument('--out',required=True);c.add_argument('--urls');c.add_argument('files',nargs='+')
 cmd.add_parser('diff').add_argument('files',nargs=2)
 args=a.parse_args()
 if args.action=='diff':diff(args.files)
 else:build(args.files,args.out,args.urls)
