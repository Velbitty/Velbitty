"""The illustration and writing miniatures for the animated Yeony Pro banner."""
from math import hypot


# Draw the tip and the ink from the same curve. The dash advances by arc length,
# so sampling at cumulative distances keeps the tool in contact through bends.
def stroke(name, start, curves, color, width, tool, duration, delay):
    points = [start]
    distance = [0.0]
    d = 'M%d %d' % start
    for segment in curves:
        d += ' C%d %d %d %d %d %d' % segment
        p0 = points[-1]
        for step in range(1, 9):
            t = step / 8
            u = 1 - t
            point = tuple(p0[i]*u**3 + 3*segment[i]*t*u**2 +
                          3*segment[i+2]*t*t*u + segment[i+4]*t**3 for i in (0, 1))
            distance.append(distance[-1]+hypot(point[0]-points[-1][0],point[1]-points[-1][1]))
            points.append(point)
    length = distance[-1]
    keys = ''.join(f'{50*s/length:.2f}%{{transform:translate({x:.2f}px,{y:.2f}px)}}'
                   for (x,y),s in zip(points,distance))
    x,y = points[-1]
    period = f'{duration}s linear {delay}s infinite'
    motion = f"""
    @keyframes {name}Tip {{
      {keys}
      58%{{transform:translate({x+3}px,{y-6}px) rotate(5deg)}}
      75%{{transform:translate({start[0]+4}px,{start[1]-10}px) rotate(-4deg)}}
      85%,100%{{transform:translate({start[0]}px,{start[1]}px)}}
    }}
    @keyframes {name}Line {{
      0%{{stroke-dashoffset:{length+1:.2f};opacity:1}}
      50%,60%{{stroke-dashoffset:0;opacity:1}}
      74%{{stroke-dashoffset:0;opacity:0}}
      75%,100%{{stroke-dashoffset:{length+1:.2f};opacity:0}}
    }}
    .{name}Tip{{animation:{name}Tip {period}}}
    .{name}Line{{animation:{name}Line {period};stroke-dasharray:{length+1:.2f}}}
    """
    # Static readers and reduced motion show the finished mark.
    art = f"""
      <path class="{name}Line" d="{d}" stroke="{color}" stroke-width="{width}"
            fill="none" stroke-linecap="round"/>
      <g class="{name}Tip" transform="translate({x} {y})">{tool}</g>"""
    return motion, art


PAINT = """
<linearGradient id="rose" x2=".28" y2="1">
  <stop stop-color="#ffa787"/><stop offset=".45" stop-color="#ff6f95"/><stop offset="1" stop-color="#ce347c"/>
</linearGradient>
<linearGradient id="gold">
  <stop stop-color="#ab6025"/><stop offset=".33" stop-color="#ffe395"/>
  <stop offset=".55" stop-color="#fff0bf"/><stop offset=".86" stop-color="#dfa044"/><stop offset="1" stop-color="#a76d2d"/>
</linearGradient>
<linearGradient id="lacquer">
  <stop stop-color="#252550"/><stop offset=".28" stop-color="#7272b2"/>
  <stop offset=".47" stop-color="#4a4c8f"/><stop offset="1" stop-color="#24234f"/>
</linearGradient>
<linearGradient id="pages">
  <stop stop-color="#fff7e2"/><stop offset=".25" stop-color="#fffef8"/><stop offset=".5" stop-color="#f5d9b7"/>
  <stop offset=".55" stop-color="#fff7e2"/><stop offset=".79" stop-color="#fffef8"/><stop offset="1" stop-color="#fee9cd"/>
</linearGradient>
"""

BRUSH = """
  <g transform="rotate(55) scale(1 .82)">
    <path d="M-5 -24Q-9 -56 -3 -89Q0 -96 3 -89Q9 -56 5 -24Z" fill="url(#lacquer)"/>
    <path d="M-5 -14L-6 -33H6L5 -14Z" fill="url(#gold)"/>
    <path d="M-5 -29H5M-5 -18H5" stroke="#a46734"/>
    <path d="M-5 -14H5Q9 -7 0 1C-1 -6 -9 -4 -5 -14Z" fill="#803e59"/>
    <path d="M-5 -8L2 -5L6 -9Q5 -3 0 1Q-1 -4 -5 -8Z" fill="#ed548d"/>
  </g>"""
PEN = """
  <g transform="rotate(21) scale(1 .87)">
    <path d="M0 0L-7 -16L-4 -22H4L7 -16Z" fill="url(#gold)" stroke="#975c2d" stroke-width="1.1"/>
    <circle cy="-13" r="1.6" fill="#593447"/><path d="M0 -13V0" stroke="#593447"/>
    <rect x="-7" y="-85" width="14" height="64" rx="6" fill="url(#lacquer)"/>
    <rect x="-7.5" y="-25" width="15" height="4" rx="1.4" fill="url(#gold)"/>
    <rect x="-7.5" y="-52" width="15" height="4" fill="url(#gold)"/>
    <rect x="-7" y="-83" width="14" height="4" rx="2" fill="url(#gold)"/>
    <rect x="-5" y="-80" width="3.5" height="23" rx="1.75" fill="#ffda84"/>
  </g>"""


def canvas():
    motion, trace = stroke('petal', (4, -10),
                           [(18,-25, 34,-9, 20,1), (17,4, 10,4, 4,-5)],
                           '#ed548d', 4.5, BRUSH, 5.2, -1.6)
    palette = ''.join(f'<circle cx="-51" cy="{y}" r="5.4" fill="{color}"/>'
                      for y,color in zip((-32,-16,0,16,32),
                                         ('#f96c91','#ffb550','#5dccb5','#45a5d9','#907be3')))
    petals = ''.join(f'<path transform="rotate({angle})" fill="url(#rose)" '
                     'd="M0 0C-12 0 -23 -13 -10 -24Q0 -31 10 -24C23 -13 12 0 0 0Z"/>'
                     for angle in (0,144,216,288))
    return motion, f"""
    <g transform="translate(-213 -119) rotate(-10)"><g class="float" style="animation-delay:-3.4s">
      <rect x="-67" y="-53" width="134" height="106" rx="16" fill="#fff" filter="url(#shadow)"/>
      <rect x="-62" y="-46" width="22" height="92" rx="11" fill="#edf2fe"/>{palette}
      <path d="M-3 -1Q5 17 -3 41" stroke="#30977c" fill="none" stroke-width="4" stroke-linecap="round"/>
      <path d="M1 32Q-20 35 -27 14Q-8 12 1 32Z" fill="#39bda7"/>
      <path d="M1 26Q11 7 34 8Q23 29 1 26Z" fill="#71cbb7"/>
      <g transform="translate(-3 -12)">{petals}<circle r="9.5" fill="#ffc147" stroke="#ffec9b" stroke-width="3"/></g>
      {trace}
    </g></g>"""


def journal():
    motion, trace = stroke('script', (10, 14),
                           [(20,12, 24,-4, 18,2), (12,8, 14,22, 27,11),
                            (34,5, 24,20, 37,12), (41,9, 39,15, 47,13)],
                           '#46406b', 2.7, PEN, 4.1, -.35)
    lines = ''.join(f'<path d="M-55 {y}Q-36 {y-5} -11 {y}" />'
                    for y in (-23,-12,-1,10,21))
    return motion, f"""
    <g transform="translate(207 126) rotate(10) scale(.94)"><g class="float" style="animation-delay:-.8s">
      <path d="M-73 -42Q-38 -52 0 -39Q38 -52 73 -42V48Q40 41 0 54Q-40 41 -73 48Z"
            fill="#94607f" stroke="#94607f" stroke-width="5" stroke-linejoin="round" filter="url(#shadow)"/>
      <path d="M-69 -42Q-35 -49 0 -36Q35 -49 69 -42V44Q35 35 0 51Q-35 35 -69 44Z"
            fill="#f0c89e" stroke="#f8e1c9" stroke-width="2"/>
      <path d="M-66 -45Q-35 -54 0 -40Q35 -54 66 -45V39Q35 30 0 46Q-35 30 -66 39Z"
            fill="url(#pages)" stroke="#fff9e9" stroke-width="2" stroke-linejoin="round"/>
      <path d="M0 -39V45" stroke="#dcb994" stroke-width="2"/>
      <path d="M-41 35L-40 56L-34 51L-28 57L-29 36Z" fill="#db5077"/>
      <g fill="none" stroke="#827493" stroke-width="3.5" stroke-linecap="round">
        {lines}<path d="M11 -23Q32 -29 55 -26 M11 -12Q32 -18 55 -15 M11 -1Q25 -5 38 -4"/>
      </g>
      {trace}
    </g></g>"""
