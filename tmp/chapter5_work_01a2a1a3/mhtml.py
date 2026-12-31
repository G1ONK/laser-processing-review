from adapt5 import *
c=get('layout_index.html')
c=c[:c.index('<header>')]+rd('bodyindex.html').strip()+'\n'+c[c.index('<script>'):]
c=c.replace('第4章 · 引文与待补证据索引','第5章 · 本组数据与引文索引')
c=c.replace('</style>',""".tag.own{background:#d7f2e5;color:#085446}
.row.gap{grid-template-columns:14% 23% 32% 31%}
.links a,.sources a{display:inline-block;margin-right:2px}
.gap.own .value{color:#175443}
@media(min-width:981px) and (max-width:1220px){.row.gap{grid-template-columns:16% 22% 30% 32%}.row.gap>div:first-child{padding-left:12px}.tag{padding:1px 5px}}
@media(max-width:980px){.row.gap{grid-template-columns:30% 1fr}.row.gap>div:nth-child(3),.row.gap>div:nth-child(4){grid-column:2}}
@media(max-width:660px){.ctrl select{max-width:100%}.row.gap:not(.colhead){display:block}nav .wrap{gap:20px}.tag{font-size:12px}.excerpt .tag{font-size:11px}}
</style>""")
c=c.replace('const catok=!vCat||vCat===item.cat||','const catok=!vCat||vCat===item.cat||(vCat==="本组"&&(item.cat.startsWith("本组")||["论文集","项目材料"].includes(item.cat)))||')
c=c.replace('/^p\\d{2}$/','/^[gq]\\d{2}$/')
c=c.replace('replace(/μ|µ/g,"u")','replace(/μ|µ/g,"u").replace(/[−–]/g,"-")')
put('layout_index.html',c)

