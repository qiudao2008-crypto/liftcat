import sys,json,base64,os
ITEMS=[
 ('站姿股四头拉伸','左腿 30 秒 * 2','一手扶墙, 左手抓左脚踝, 脚跟拉向屁股. 两膝并拢, 左膝朝地, 收腹尾骨下卷, 髋往前推一点. 拉伸感在大腿前侧; <b>膝盖疼就松一点, 不硬拉</b>.',80),
 ('站姿腘绳拉伸','左腿 30 秒 * 2','左脚跟放在前面着地 (或放低台阶), 脚尖勾起, 膝盖微弯不锁死. 背平直, 屁股往后推, 从髋往前倾到大腿后侧有拉伸感就停. <b>腰背不弓, 不去够脚尖</b>.',81),
 ('坐椅子伸膝','左腿 15 次 * 2','坐直背靠椅背, 慢慢伸直左膝, 脚尖往回勾, 快伸直就停 2 秒, 再慢放. 不负重, <b>膝盖不锁死</b>.',82),
]
def li(i,name,chip,desc,src):
    return (f'<li class="ex" data-key="knee-左膝-{i}"><button class="num" type="button" id="b-knee-左膝-{i}" aria-pressed="false" aria-label="标记第 {i} 个动作完成">{i}</button>'
            f'<div class="body"><h3>{name}<span class="chip">{chip}</span></h3><p class="desc">{desc}</p></div>'
            f'<img src="{src}" width="1200" height="744" loading="lazy" alt="{name} 示意图"></li>')
def edits(src):
    panel='<section class="panel" id="p-knee" data-tab="knee" hidden>\n<h2 class="phase"><span>左膝专用</span><i>3 个动作</i></h2><ol class="list">\n'
    panel+='\n'.join(li(i+1,n,c,d,src(num)) for i,(n,c,d,num) in enumerate(ITEMS))+'\n</ol>\n</section>\n'
    return [
     ('.extra a{color:inherit;text-decoration:underline;text-underline-offset:2px}',
      '.extra a{color:inherit;text-decoration:underline;text-underline-offset:2px}\n.extra{display:flex;justify-content:space-between;align-items:center;gap:8px}\n.extra a.kneebtn{flex:none;text-decoration:none;padding:4px 12px;border-radius:999px;border:1.5px solid var(--warn);color:var(--warn);font-weight:600;font-size:13px}'),
     ('<p class="extra">不常用: <a href="#flight" data-tab="flight">长途飞行</a> · <a href="#drive" data-tab="drive">长途开车</a></p>',
      '<p class="extra"><span>不常用: <a href="#flight" data-tab="flight">长途飞行</a> · <a href="#drive" data-tab="drive">长途开车</a></span><a class="kneebtn" href="#knee" data-tab="knee">左膝专用</a></p>'),
     ("if(id!=='flight'&&id!=='drive')","if(id!=='flight'&&id!=='drive'&&id!=='knee')"),
     ('</section>\n  <p class="foot">','</section>\n'+panel+'  <p class="foot">'),
    ]
if sys.argv[1]=='json':
    print(json.dumps([{'old_text':a,'new_text':b} for a,b in edits(lambda n:f'img/{n}.webp')],ensure_ascii=False))
else:
    p,imgdir=sys.argv[2],sys.argv[3]; s=open(p,encoding='utf8').read()
    for a,b in edits(lambda n:'data:image/webp;base64,'+base64.b64encode(open(os.path.join(imgdir,f'{n}.webp'),'rb').read()).decode()):
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s); print('ok')
