import re,glob
FONT='<style>@font-face{font-family:Fraunces;src:url(/node_modules/@fontsource-variable/fraunces/files/fraunces-latin-wght-normal.woff2) format("woff2");font-weight:100 900}@font-face{font-family:"Instrument Sans";src:url(/node_modules/@fontsource-variable/instrument-sans/files/instrument-sans-latin-wght-normal.woff2) format("woff2");font-weight:400 700}</style>'
for f in glob.glob('*.html'):
    if f.startswith('test-'): continue
    s=open(f).read(); s=re.sub(r'<link[^>]*fonts\.g(oogleapis|static)\.com[^>]*>','',s).replace('</head>',FONT+'</head>')
    open('test-'+f,'w').write(s)
