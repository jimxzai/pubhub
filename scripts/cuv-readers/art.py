"""Original vector emblems for the reading guides. Coordinates in a 360 square."""
def emblem(key, desc):
    ink, sky, gold, pale = 'var(--ink)', 'var(--sky)', '#f1bb62', '#fff1ce'
    def path(d,fill=ink,stroke='none',w=0):
        return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round"/>'
    def disc(x,y,r,f=gold):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
    def block(x,y,w,h,f=ink):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
    def star(x,y,r):
        return f'<g transform="translate({x} {y}) scale({r/10})">'+path('M0 -12 Q1 0 9 0 Q1 1 0 12 Q-1 1 -9 0 Q-1 0 0 -12',pale)+'</g>'
    s=block(0,0,360,360,sky)
    night=key in ['1-samuel','esther']
    if night:
        s+=block(0,0,360,360,ink)+disc(125,90,35,pale)+disc(137,80,34,ink)
        s+=''.join(star(*p) for p in [(187,43,7),(208,98,5),(245,76,12),(278,128,6),(80,145,6),(163,122,4),(107,193,7),(247,174,4)])
    else:
        s+=disc(213,124,78,pale)
        s+=path('M0 142Q110 188 183 144T365 96V360H0Z',gold)
    s+=path('M0 131Q110 158 167 198T360 154V360H0Z',pale if night else sky)
    s+=path('M0 242Q90 172 196 199T360 165V360H0Z',gold if night else pale)
    s+=path('M0 217Q110 269 224 228T360 235V360H0Z')
    if key=='ruth':
        for x,y,a in [(165,284,-27),(185,291,3),(196,303,32)]:
            s+=f'<g transform="translate({x} {y}) rotate({a})">'+path('M0 0V-178','none',ink,4)
            s+=path('M-2 0V-68Q-35 -117 -40 -109Q-25 -41 -2 0M2 -5Q38 -48 41 -85Q14 -72 2 -44')
            for j in range(5):
                for i in [-1,1]:
                    s+=f'<g transform="translate(0 {-90-j*20}) scale({i},1)">'+path('M1 0Q22 -4 22 -31Q0 -21 1 0',ink,gold,1.5)+'</g>'
            s+=path('M0 -182Q-16 -202 0 -220Q16 -202 0 -182',ink,gold,1.5)+'</g>'
    elif key=='john':
        s+=path('M20 4C36 157 194 61 172 153M143 100Q233 40 324 94','none',ink,8)
        s+=path('M135 101Q51 77 57 180L82 164L74 189Q143 171 135 101M188 83Q279 53 274 162L254 148L261 176Q190 160 188 83')
        for i in range(4):
            for j in range(4-i):
                x=174+27*j-13.5*(3-i)
                s+=disc(x,146+24*i,15,gold)+disc(x,146+24*i,13,ink)+disc(x-4,142+24*i,2.7,sky)
    elif key=='luke':
        s+=block(173,99,92,107)+path('M193 206V148A24 24 0 0 1 241 148V206Z',pale)
        s+=path('M193 205C140 222 268 226 143 241Q62 255 69 319H237C79 248 333 248 241 205Z',gold)
        s+=path('M193 206V134L212 147V206Z',sky)+disc(208,178,2,ink)
    elif key=='joshua':
        for y in range(251,317,14):
            s+=path(f'M0 {y}q30 -12 60 0t60 0t60 0t60 0t60 0t60 0','none',sky,2)
        for i,n in enumerate([6,4,2]):
            for j in range(n):
                x=180+36*(j-(n-1)/2)
                s+=f'<g transform="translate({x} {226-26*i})">'+path('M-17 10L-16 -4Q-9 -21 12 -13L18 6L11 10Z',ink,gold,1.5)+'</g>'
    elif key=='judges':
        s+=path('M129 268Q162 201 149 111L162 110Q183 187 155 256Z')
        for a in [-110,-78,-47,-18,20,55,87,116]:
            s+=f'<g transform="translate(156 121) rotate({a})">'+path('M0 4Q-4 -88 74 -84Q42 -76 39 -52L32 -62L33 -42L25 -51L23 -33L15 -40Z')+'</g>'
    elif key=='1-kings':
        for x in [102,222]:
            s+=block(x,119,36,114)+block(x-7,220,50,11)+block(x-6,110,48,7)
            s+=path(f'M{x-10} 87h56l-11 21h-34Z')
            for i in range(3):s+=block(x+7+i*8,128,2,84,gold)
        for i in range(4):s+=block(74-i*12,232+i*14,212+i*24,12)
    elif key=='nehemiah':
        for i in range(7):
            for j in range(9):
                s+=block(-42+(i%2)*24+j*48,126+i*22,46,20)
        s+=path('M139 291V192A41 41 0 0 1 221 192V291Z',gold)+path('M151 291V195A29 29 0 0 1 209 195V291Z',pale)
        s+=path('M123 306L166 232H194L235 306Z',sky)
    elif key=='esther':
        s+=path('M106 231L82 154L135 189L180 113L225 189L278 154L254 231Z',gold,ink,4)
        s+=block(106,231,148,17,gold)+block(106,232,148,4)+path('M180 159L201 193L180 219L159 193Z')
        for x,y in [(82,154),(180,113),(278,154)]:s+=disc(x,y,8,pale)
    else:
        s+=disc(115,187,39,ink)+disc(115,187,23,gold)
        s+=path('M94 179Q175 163 259 148L229 204Q208 252 145 237Q103 221 94 179Z',ink,gold,3)
        s+=path('M249 151C195 114 259 107 237 59Q305 123 249 151',gold if night else ink)
        s+=path('M249 150Q230 137 253 109Q267 138 249 150',pale)
        s+=path('M123 196Q166 212 225 178','none',gold,3)+block(134,240,86,8,gold)
        if key=='2-kings':s+=path('M0 281Q80 244 149 273T360 260V314H0Z',sky)
    return f'<svg viewBox="0 0 360 360" role="img" aria-label="{desc}"><title>{desc}</title><defs><clipPath id="window"><path d="M38 309V154A142 142 0 0 1 322 154V309Z"/></clipPath></defs><g clip-path="url(#window)">{s}</g><path d="M30 318V154A150 150 0 0 1 330 154V318Z" fill="none" stroke="#b88c50" stroke-width="1.4"/></svg>'
