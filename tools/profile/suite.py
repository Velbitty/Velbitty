"""Self-contained animated artwork for the Yeony App profile banner and app links.

sync_suite.py keeps the header logo and both icon sets in sync with yeony.app.
Use the original header image, including the transparent padding.
"""
from base64 import b64encode
from functools import cache
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET
import json

HERE = Path(__file__).parent
ASSETS = HERE / 'suite-assets'
SLUGS = ('illustracy', 'posity', 'chordity', 'posty', 'analog-soul', 'upscaly')
TINTS = ('#acb9ff', '#ffc582', '#dda3ff', '#ffa6bd', '#f4c784', '#7be0db')
REDUCE = '@media(prefers-reduced-motion:reduce){*{animation:none!important}.sweep{display:none}}'


def asset(key):
    pattern = 'yeony-*.*' if key == 'logo' else key + '.*'
    matches = list(ASSETS.glob(pattern))
    if len(matches) != 1:
        raise ValueError(f'Expected one Yeony App asset for {key}, found {len(matches)}')
    return matches[0]


def data(path):
    raw = path.read_bytes()
    fmt = {'.jpg': 'jpeg', '.svg': 'svg+xml'}.get(path.suffix, path.suffix[1:])
    return f'data:image/{fmt};base64,' + b64encode(raw).decode('ascii')


@cache
def fonts():
    return json.loads((HERE / 'latin-glyphs.json').read_text())


def label(text, x, baseline, size, color, tracking=0, center=False, weight='bold'):
    """Use the profile's existing font outlines even in an isolated SVG image."""
    font = fonts()[weight]
    scale = size / font['units']
    letters = []
    pos = 0
    for char in text:
        glyph = font['chars'][char]
        if char != ' ':
            letters.append(f'<path transform="translate({pos:.2f} 0)" d="{glyph["d"]}"/>')
        pos += glyph['advance'] + tracking * font['units']
    width = (pos - tracking * font['units']) * scale
    left = x - width / 2 if center else x
    return (f'<g aria-label="{escape(text)}" fill="{color}" '
            f'transform="translate({left:.2f} {baseline}) scale({scale} {-scale})">'
            + ''.join(letters) + '</g>')


def write(dest, width, height, title, defs, styles, content):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
           f'width="{width}" height="{height}" role="img" aria-labelledby="title">\n'
           f'<title id="title">{escape(title)}</title>\n<defs>{defs}</defs>\n'
           f'<style>{styles}\n{REDUCE}</style>\n{content}\n</svg>\n')
    if dest.parent.name == 'liberal':
        svg = '\n'.join(line.rstrip() for line in svg.split('\n'))
    ET.fromstring(svg)
    dest.write_text(svg, encoding='utf-8')


MOTION = """
@keyframes cloud {0%,100%{transform:translate(-33px,13px)}50%{transform:translate(48px,-17px)}}
@keyframes tide {0%,100%{transform:translateY(13px) skewY(-1.5deg)}50%{transform:translateY(-18px) skewY(1.5deg)}}
@keyframes float {0%,100%{transform:translateY(8px) rotate(-2deg)}50%{transform:translateY(-10px) rotate(2deg)}}
@keyframes glimmer {0%,100%{opacity:.43;transform:scale(.64)}50%{opacity:1;transform:scale(1.13)}}
@keyframes spin {from{transform:rotate(0deg)}to{transform:rotate(360deg)}}
@keyframes beam {0%,12%{transform:translateX(-330px)}51%,100%{transform:translateX(330px)}}
@keyframes meter {0%,100%{transform:scaleY(.4)}28%{transform:scaleY(1)}58%{transform:scaleY(.26)}80%{transform:scaleY(.78)}}
@keyframes arrow {0%,55%,100%{transform:translate(0,0)}75%{transform:translate(4px,-4px)}}
.cloud{animation:cloud 9s ease-in-out infinite}
.tide{animation:tide 7s ease-in-out infinite}
.float{animation:float 5.8s ease-in-out infinite}
.twinkle{animation:glimmer 3.6s ease-in-out infinite}
.sweep{animation:beam 6.6s ease-in-out infinite}
.arrow{animation:arrow 3.2s ease-in-out infinite}
.bar{animation:meter 1.65s ease-in-out infinite}
"""
PAINT = """
<linearGradient id="paper" x2="1" y2=".55">
 <stop stop-color="#fff9f7"/><stop offset=".49" stop-color="#f2f7ff"/><stop offset="1" stop-color="#fff4f4"/>
</linearGradient>
<linearGradient id="rim" x2="1" y2=".72">
 <stop stop-color="#ecdbe6"/><stop offset=".35" stop-color="#acddea"/><stop offset=".65" stop-color="#c2c0fd"/><stop offset="1" stop-color="#ffc6ce"/>
</linearGradient>
<linearGradient id="spectrum" x2="1" y2=".22">
 <stop stop-color="#2ccaca"/><stop offset=".32" stop-color="#68a7ff"/><stop offset=".63" stop-color="#9771ed"/><stop offset="1" stop-color="#ed90c7"/>
</linearGradient>
<linearGradient id="button" x2="1" y2=".5">
 <stop stop-color="#262c4a"/><stop offset=".58" stop-color="#3b3669"/><stop offset="1" stop-color="#52487d"/>
</linearGradient>
<linearGradient id="pro" x2="1" y2=".5">
 <stop stop-color="#138dbe"/><stop offset=".45" stop-color="#4669eb"/><stop offset="1" stop-color="#943be1"/>
</linearGradient>
<linearGradient id="glass" x2=".65" y2="1">
 <stop stop-color="#fff" stop-opacity=".97"/><stop offset="1" stop-color="#fff" stop-opacity=".62"/>
</linearGradient>
<linearGradient id="flare">
 <stop stop-color="#fff" stop-opacity="0"/><stop offset=".42" stop-color="#fff" stop-opacity=".1"/>
 <stop offset=".56" stop-color="#fff" stop-opacity=".55"/><stop offset=".67" stop-color="#fff" stop-opacity=".18"/>
 <stop offset="1" stop-color="#fff" stop-opacity="0"/>
</linearGradient>
<radialGradient id="pearl" cx=".34" cy=".23" r=".84">
 <stop stop-color="white"/><stop offset=".18" stop-color="#fff3d9"/><stop offset=".5" stop-color="#ffbccf"/>
 <stop offset=".82" stop-color="#978ddc"/><stop offset="1" stop-color="#b1dcf8"/>
</radialGradient>
<radialGradient id="aqua" cx=".3" cy=".26" r=".82">
 <stop stop-color="#fff"/><stop offset=".21" stop-color="#bdfffb"/><stop offset=".58" stop-color="#6cd8f2"/>
 <stop offset=".84" stop-color="#7d80e1"/><stop offset="1" stop-color="#c8b4ff"/>
</radialGradient>
<filter id="shadow" x="-50%" y="-60%" width="200%" height="240%">
 <feDropShadow dx="0" dy="13" stdDeviation="12" flood-color="#424584" flood-opacity=".19"/>
</filter>
<path id="star" d="M0-14C1.9-3.5 3.5-1.9 14 0C3.5 1.9 1.9 3.5 0 14C-1.9 3.5-3.5 1.9-14 0C-3.5-1.9-1.9-3.5 0-14Z"/>
"""


def aurora(w, h, mobile, colors=('#77e6ed', '#a5acff', '#ffc1df', '#ffddad', '#ffffff')):
    defs = ''.join(f'<radialGradient id="cloud{i}"><stop stop-color="{color}"/>'
                   f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
                   for i, color in enumerate(colors))
    # Sky, violet, rose and apricot pools drift behind a clear reading area.
    pools = [(.55, .47, .29, .60, .74), (.82, .55, .31, .75, .70),
             (.85, .04, .35, .50, .83), (.97, .95, .27, .48, .76),
             (.73, .46, .24, .48, .91), (.02, .96, .43, .54, .49),
             (.17, .04, .37, .44, .33), (.18, .42, .35, .58, .87)]
    if mobile:
        pools = [(.17,.53,.58,.43,.67), (.65,.63,.60,.39,.72),
                 (.93,.33,.56,.46,.76), (.05,.96,.51,.33,.69),
                 (.5,.54,.45,.28,.80), (.78,.98,.49,.28,.53),
                 (.02,.03,.55,.36,.44), (.5,.11,.72,.27,.9)]
    clouds = []
    for i, (cx,cy,rx,ry,opacity) in enumerate(pools):
        color = [0,1,2,3,4,0,2,4][i]
        clouds.append(f'<ellipse class="cloud" style="animation-delay:-{i*1.43:.2f}s" '
                      f'cx="{w*cx:.1f}" cy="{h*cy:.1f}" rx="{w*rx:.1f}" ry="{h*ry:.1f}" '
                      f'opacity="{opacity}" fill="url(#cloud{color})"/>')
    return defs, ''.join(clouds)


def ribbons():
    """Fine strands change inclination in two independently moving layers."""
    layers = []
    for index, color in enumerate(('url(#spectrum)', '#fff')):
        lines = []
        for i in range(15):
            d = (f'M-100 {298+i*11} C130 {520+i*4} 340 {497-i*12} 575 {320+i*6} '
                 f'S940 {422-i*9} 1310 {25+i*15}')
            lines.append(f'<path d="{d}" stroke-width="{1.1 if i%4 else 2.1}"/>')
        layers.append(f'<g class="tide" style="animation-delay:-{index*3.5}s" fill="none" '
                      f'stroke="{color}" opacity="{.25 if index==0 else .76}">'+''.join(lines)+'</g>')
    return ''.join(layers)


def orbit(rx, ry, angle, period, delay, radius, paint):
    # Squash the orbit, then undo its rotation and foreshortening on the bead.
    # Both depth passes use identical clocks so the bead never jumps at the rim.
    k = ry/rx
    timing = f'spin {period}s linear {delay}s infinite'
    return f"""
    <g transform="rotate({angle})">
      <ellipse rx="{rx}" ry="{ry}" fill="none" stroke="white" stroke-opacity=".87" stroke-width="2"/>
      <ellipse rx="{rx}" ry="{ry}" fill="none" stroke="url(#spectrum)" stroke-opacity=".42" stroke-width="1.3"/>
      <g transform="scale(1 {k:.7f})">
        <g style="animation:{timing}">
          <path d="M{rx-70} -{(rx**2-(rx-70)**2)**.5:.2f} A{rx} {rx} 0 0 1 {rx} 0"
             stroke="white" stroke-width="4" stroke-linecap="round" fill="none" opacity=".9"/>
          <g transform="translate({rx} 0)"><g style="animation:{timing} reverse">
            <g transform="scale(1 {1/k:.7f})"><circle r="{radius}" fill="url(#{paint})"
              stroke="#ffffff" stroke-width="1.4"/><circle cx="-4" cy="-5" r="2.7" fill="white"/></g>
          </g></g>
        </g>
      </g>
    </g>"""


def picture_frame():
    coast = data(HERE.parent / 'portfolio/assets/coast-profile.jpg')
    return f"""
    <g transform="translate(-207 117) rotate(-12)"><g class="float" style="animation-delay:-2.1s">
      <rect x="-72" y="-56" width="144" height="112" rx="11" fill="#fff" filter="url(#shadow)"/>
      <image href="{coast}" x="-65" y="-49" width="130" height="90"
             preserveAspectRatio="xMidYMid slice" clip-path="url(#print)"/>
    </g></g>"""


def player():
    bars = []
    for i, height in enumerate([11,23,37,22,34,54,29,47,26,19,30,41,24,13,9]):
        bars.append(f'<rect class="bar" style="animation-delay:-{(i*.31)%1.65:.2f}s" '
                    f'x="{i*7-51}" y="{-height/2}" width="4.7" height="{height}" rx="2.35" '
                    f'fill="{("#2ebcc8","#4299eb","#736dee","#a45fde","#df80b8")[i//3]}"/>')
    return f"""
    <g transform="translate(193 -126) rotate(10)"><g class="float" style="animation-delay:-4.2s">
      <rect x="-70" y="-50" width="140" height="100" rx="22" fill="url(#glass)"
            stroke="white" stroke-width="2" filter="url(#shadow)"/>
      <g transform="translate(0 -8)">{''.join(bars)}</g>
      <path d="M-50 23L-50 35L-40 29Z" fill="#7469ce"/>
      <rect x="-30" y="27" width="80" height="4" rx="2" fill="#d5d8f1"/>
      <rect x="-30" y="27" width="46" height="4" rx="2" fill="url(#spectrum)"/>
      <circle cx="16" cy="29" r="4.6" fill="#8f74e8"/>
    </g></g>"""


def ornaments():
    parts = []
    for i, (x,y,r,color) in enumerate([
        (-233,-31,14,'pearl'), (103,156,15,'aqua'), (257,33,8,'pearl'),
        (-108,-153,7,'aqua'), (-288,7,7,'aqua'), (-40,168,6,'pearl')
    ]):
        parts.append(f'<g transform="translate({x} {y})"><circle class="float" '
                     f'style="animation-delay:-{i*1.3}s" r="{r}" fill="url(#{color})"/></g>')
    for i, (x,y,scale) in enumerate([
        (-91,-146,.63),(-65,-156,.37),(58,-134,.52),(213,-31,.8),
        (206,30,.92),(224,45,.39),(-96,116,.75),(-250,22,.52)
    ]):
        parts.append(f'<g transform="translate({x} {y}) scale({scale})">'
                     f'<use href="#star" class="twinkle" style="animation-delay:-{i*.87}s" '
                     f'fill="#fff" stroke="#b4a6f2" stroke-width=".6"/></g>')
    return ''.join(parts)


def banner(out, mobile, *, liberal=False):
    w,h = (640,752) if mobile else (1200,460)
    cx,cy = (320,408) if mobile else (883,230)
    if liberal:
        if __package__:
            from . import suite_liberal
        else:
            import suite_liberal
        scenes, motion = suite_liberal.ornaments()
        colors = suite_liberal.warm(PAINT)
        clouds, sky = aurora(w, h, mobile, suite_liberal.CLOUDS)
        logo, name, domain = 'mytyl', 'Liberal Suite', 'mytyl.app'
        brand, suffix = 'Mytyl', 'App'
        size, spacing = 98, 0
        # Leave room below the baseline for both descending p strokes.
        suffix_x, suffix_width, suffix_height = 292, 198, 115
        ink, muted, arrow = '#37191d', '#704241', '#ffca93'
    else:
        if __package__:
            from . import suite_creative
        else:
            import suite_creative
        draw_motion, canvas = suite_creative.canvas()
        ink_motion, journal = suite_creative.journal()
        scenes = ornaments() + picture_frame() + player() + canvas + journal
        motion = draw_motion + ink_motion
        colors = PAINT + suite_creative.PAINT
        clouds, sky = aurora(w,h,mobile)
        logo, name, domain = 'logo', 'Creative Suite', 'yeony.app'
        brand, suffix = 'Yeony', 'App'
        size, spacing = 98, -.035
        suffix_x, suffix_width, suffix_height = 306, 190, 115
        ink, muted, arrow = '#232b49', '#495171', '#aef6ff'
    # Use the mark's own alpha for its moving reflection, never a traced shape.
    defs = colors + clouds + f"""
    <clipPath id="page"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="34"/></clipPath>
    <clipPath id="print"><rect x="-65" y="-49" width="130" height="90" rx="6"/></clipPath>
    <clipPath id="front"><rect x="-340" y="0" width="680" height="220"/></clipPath>
    <clipPath id="back"><rect x="-340" y="-220" width="680" height="220"/></clipPath>
    <image id="mark" href="{data(asset(logo))}" x="-185" y="-185" width="370" height="370"/>
    <mask id="shine" maskUnits="userSpaceOnUse" x="-185" y="-185" width="370" height="370"
          style="mask-type:alpha"><use href="#mark"/></mask>
    <mask id="pro-type" maskUnits="userSpaceOnUse" x="{suffix_x-9}" y="-94" width="{suffix_width+27}" height="{suffix_height+11}">
      {label(suffix,suffix_x,0,size,'white',spacing)}
    </mask>
    <clipPath id="pill"><rect width="236" height="70" rx="35"/></clipPath>
    """
    # The brand and call to action stay upright while the artwork moves around them.
    title_x,title_y = (79,111) if mobile else (63,162)
    subtitle = label(name, 241 if mobile else 3, 86, 60, muted, -.045, mobile, 'regular')
    wordmark = f"""
    <g transform="translate({title_x} {title_y})">
      {label(brand,0,0,size,ink,spacing)}
      <rect x="{suffix_x}" y="-85" width="{suffix_width}" height="{suffix_height}" fill="url(#pro)" mask="url(#pro-type)"/>
      {subtitle}
    </g>"""
    bx,by = (202,635) if mobile else (66,302)
    button = f"""
    <g transform="translate({bx} {by})">
      <rect width="236" height="70" rx="35" fill="url(#button)" filter="url(#shadow)"/>
      <g clip-path="url(#pill)">
        <rect width="236" height="70" rx="35" fill="none" stroke="url(#spectrum)" stroke-width="3"/>
        <g transform="translate(118 35)"><g class="sweep" style="animation-delay:-2s">
          <rect x="-62" y="-80" width="124" height="160" transform="skewX(-22)" fill="url(#flare)" opacity=".45"/>
        </g></g>
      </g>
      {label(domain,102 if liberal else 96,44,31,'#ffffff',-.025,True)}
      <path d="M184 44L202 26M185 26H202V43" class="arrow" stroke="{arrow}" stroke-width="3.4"
           fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    </g>"""
    ring = orbit(290,109,-18,10.4,-1.2,13,'pearl')
    waves = 'translate(-425 220) scale(.93 1.04)' if mobile else 'translate(0 0)'
    art = f"""
    <g clip-path="url(#page)">
      <rect width="{w}" height="{h}" fill="url(#paper)"/>{sky}
      <g transform="{waves}">{ribbons()}</g>
      <g transform="translate({cx} {cy}) scale({.94 if mobile else 1})">
        <g opacity=".85">{orbit(246,151,22,14.4,-7.25,10,'aqua')}</g>
        <g clip-path="url(#back)">{ring}</g>
        <g class="float">
          <use href="#mark" filter="url(#shadow)"/>
          <g mask="url(#shine)"><g class="sweep">
            <rect x="-78" y="-190" width="156" height="380" fill="url(#flare)" transform="skewX(-22)"/>
          </g></g>
        </g>
        <g clip-path="url(#front)">{ring}</g>
        {scenes}
      </g>
      {wordmark}{button}
    </g>
    <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="34" fill="none" stroke="url(#rim)" stroke-width="2"/>"""
    write(out / ('banner-mobile.svg' if mobile else 'banner.svg'), w, h,
          f'{brand} {suffix} {name} · {domain}', defs, MOTION + motion, art)


def tile(out, slug, name, i, *, pro_only=False, tint=None):
    """One real link per app. Use more space for its mark at phone widths."""
    tint = tint or TINTS[i]
    alternate = '' if pro_only else f'''
        <image class="reference" opacity="0" href="{data(asset(slug+'-reference'))}" x="-36" y="-36" width="72" height="72" clip-path="url(#icon)"/>'''
    defs = f"""
    <linearGradient id="paper" x2=".3" y2="1">
      <stop stop-color="{tint}"/><stop offset=".95" stop-color="#f8faff"/>
    </linearGradient>
    <clipPath id="icon"><rect x="-36" y="-36" width="72" height="72" rx="17"/></clipPath>
    <radialGradient id="shade"><stop stop-color="{tint}"/><stop offset="1" stop-color="{tint}" stop-opacity="0"/></radialGradient>"""
    css = """
    @keyframes drift {0%,60%,100%{transform:translateY(0)}78%{transform:translateY(-7px)}}
    .app{animation:drift 6s ease-in-out infinite}
    @keyframes alternate {0%,65%,94%,100%{opacity:0}70%,89%{opacity:1}}
    .reference{animation:alternate 12s ease-in-out infinite}
    @media(max-width:96px){.name,.panel{display:none}.badge{transform:translate(96px,75px) scale(1.77)}}
    """
    if pro_only:
        css = css[:css.index('    @keyframes alternate')] + css[css.index('    @media'):]
    art = f"""
    <g class="panel">
      <rect x="5" y="3" width="182" height="144" rx="25" fill="#fcfdff"/>
      <rect x="5" y="3" width="182" height="144" rx="25" fill="url(#paper)" fill-opacity=".38" stroke="{tint}" stroke-opacity=".6" stroke-width="1.5"/>
    </g>
    <g class="badge" transform="translate(96 59)">
      <ellipse cy="33" rx="53" ry="16" fill="url(#shade)"/>
      <g class="app" style="animation-delay:{i*.68-4.2:.2f}s">
        <image href="{data(asset(slug))}" x="-36" y="-36" width="72" height="72" clip-path="url(#icon)"/>{alternate}
      </g>
    </g>
    <g class="name">{label(name,96,126,21,'#282e48',-.02,True)}</g>"""
    write(out / (slug+'.svg'),192,150,name,defs,css,art)


def build(out, names):
    out.mkdir(parents=True, exist_ok=True)
    for mobile in (False, True):
        banner(out, mobile)
    for index, slug in enumerate(SLUGS):
        tile(out, slug, names[slug], index)


LIBERAL = {'yacktail':'Yacktail', 'pansamurai':'Pansamurai'}


def build_liberal(out):
    out.mkdir(parents=True, exist_ok=True)
    for mobile in (False, True):
        banner(out, mobile, liberal=True)
    for i, (slug, name) in enumerate(LIBERAL.items()):
        tile(out, slug, name, i, pro_only=True, tint=('#ffcd38', '#77a6c7')[i])
