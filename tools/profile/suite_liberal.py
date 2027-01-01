"""Two self-contained miniatures for the Liberal Suite mark."""


def ornaments():
    css = """
    @keyframes lsHover{0%,100%{transform:translateY(5px)}50%{transform:translateY(-5px)}}
    .lsMedical{animation:lsHover 6.4s ease-in-out -1.8s infinite}
    .lsLaw{animation:lsHover 7s ease-in-out -4.6s infinite}
    @keyframes lsECG{0%{stroke-dashoffset:132}55%,83%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
    .lsTrace{animation:lsECG 3.6s linear -1.3s infinite;stroke-dasharray:132}
    @keyframes lsRock{0%,100%{transform:rotate(0deg)}23%{transform:rotate(7deg)}55%{transform:rotate(-5deg)}76%{transform:rotate(1deg)}}
    @keyframes lsLevel{0%,100%{transform:rotate(0deg)}23%{transform:rotate(-7deg)}55%{transform:rotate(5deg)}76%{transform:rotate(-1deg)}}
    .lsBeam{animation:lsRock 6.8s ease-in-out -2s infinite}
    .lsPan{animation:lsLevel 6.8s ease-in-out -2s infinite}
    """
    # Counter-rotate each chain at its own pivot so the pans remain level.
    pans = ''.join(f"""
      <g transform="translate({x} 1)"><g class="lsPan">
        <path d="M-16 34L0 0L16 34M0 0V34" fill="none" stroke="#b16b29" stroke-width="2.2"/>
        <path d="M-16 34L0 0L16 34M0 0V34" fill="none" stroke="#ffe7a0" stroke-width="1"/>
        <circle r="3.6" fill="url(#lsGold)" stroke="#a46320"/>
        <path d="M-17 34Q-14 44 0 44Q14 44 17 34Z" fill="url(#lsGold)" stroke="#9f551a" stroke-width="1.3"/>
        <path d="M-17 34H17" stroke="#ffdc7f" stroke-width="3.2" stroke-linecap="round"/>
      </g></g>""" for x in (-31, 31))
    art = f"""
    <defs>
      <linearGradient id="lsGold" x2=".9" y2=".3">
        <stop stop-color="#ad5318"/><stop offset=".25" stop-color="#ffc765"/>
        <stop offset=".46" stop-color="#fff4bf"/><stop offset=".8" stop-color="#edac44"/><stop offset="1" stop-color="#a35e21"/>
      </linearGradient>
      <linearGradient id="lsNavy" x2=".2" y2="1">
        <stop stop-color="#307780"/><stop offset="1" stop-color="#132e48"/>
      </linearGradient>
      <radialGradient id="lsSilver" cx=".3" cy=".2" r=".85">
        <stop stop-color="#fff"/><stop offset=".67" stop-color="#cadfe5"/><stop offset="1" stop-color="#748caa"/>
      </radialGradient>
      <path id="lsPulse" d="M-33 -32H-23Q-18 -41 -14 -32H-8L-4 -28L1 -47L6 -20L10 -32H17Q21 -39 26 -32H33"/>
    </defs>
    <g transform="translate(-248 -118) rotate(-8)"><g class="lsMedical" stroke-linecap="round" stroke-linejoin="round">
      <rect x="-46" y="-58" width="92" height="118" rx="14" fill="#d7796e"/>
      <rect x="-46" y="-61" width="92" height="118" rx="14" fill="#fff6f1" stroke="#fff" stroke-width="2"/>
      <rect x="-40" y="-54" width="80" height="41" rx="8" fill="url(#lsNavy)"/>
      <g fill="none" stroke="#7bffda" stroke-width="3.2">
        <use href="#lsPulse" opacity=".27"/><use href="#lsPulse" class="lsTrace"/>
      </g>
      <g fill="none">
        <path d="M-23 -2C-43 -6 -34 30 -14 28C5 30 12 -5 -5 -2" stroke="#628395" stroke-width="5"/>
        <path d="M-23 -3C-43 -7 -34 29 -14 27C5 29 12 -6 -5 -3" stroke="#c2e2e8" stroke-width="2.5"/>
        <path d="M-25 -2H-21M-7 -2H-3" stroke="#224462" stroke-width="7"/>
        <path d="M-29 19Q-14 38 0 19M-14 29C-13 54 25 53 25 32" stroke="#123e52" stroke-width="7"/>
        <path d="M-29 18Q-14 37 0 18M-14 28C-13 53 25 52 25 31" stroke="#30838b" stroke-width="2.5"/>
      </g>
      <rect x="22" y="22" width="6" height="13" fill="url(#lsSilver)"/>
      <circle cx="25" cy="14" r="13" fill="url(#lsSilver)" stroke="#1b4259" stroke-width="2.8"/>
      <circle cx="25" cy="14" r="8" fill="#f6fcff" stroke="#88a3b1" stroke-width="1.5"/>
      <circle cx="25" cy="14" r="3" fill="#266b79"/>
    </g></g>
    <g transform="translate(248 112)"><g class="lsLaw" stroke-linejoin="round">
      <g transform="rotate(5)">
        <path d="M45 34H-33Q-46 34 -46 47Q-46 60 -33 60H45Z" fill="#183446"/>
        <path d="M44 38H-23V56H44Q39 47 44 38Z" fill="#fff4d7"/>
        <path d="M-22 43H42M-22 51H42" stroke="#d8b585" stroke-width="1.4"/>
        <rect x="-47" y="32" width="30" height="28" rx="9" fill="url(#lsNavy)"/>
        <path d="M-38 33V59M-26 33V59" stroke="#f6c376" stroke-width="2.5"/>
        <path d="M12 45H23V68L17 63L12 68Z" fill="#d43137"/>
        <path d="M-45 33H48L39 21H-32Z" fill="#255960" stroke="#163f4e" stroke-width="2.4"/>
      </g>
      <g fill="url(#lsGold)" stroke="#a66520" stroke-width="1.4">
        <path d="M-3 -47H3L4 12Q4 19 13 20V25H-13V20Q-4 19 -4 12Z"/>
        <rect x="-19" y="22" width="38" height="5" rx="2.5"/>
        <path d="M0 -63Q10 -52 0 -47Q-10 -52 0 -63Z"/>
        <g transform="translate(0 -39)">
          <g class="lsBeam">
            <path d="M-32 -2C-18 3 -12 -9 0 -6C12 -9 18 3 32 -2V3C20 9 14 -3 0 0C-14 -3 -20 9 -32 3Z"/>
            {pans}
          </g>
          <circle r="7"/><circle r="3.2" fill="#135759"/>
        </g>
      </g>
    </g></g>"""
    return art, css


# Warm variants of the common banner gradients, matched to the red ribbon mark.
CLOUDS = ('#ffb38e', '#fb8378', '#ffd9a1', '#f8aec2', '#ffffff')
PALETTE = {
    '#f2f7ff':'#fff6eb', '#fff4f4':'#fff0ec', '#ecdbe6':'#f3ded7',
    '#acddea':'#f5c4a9', '#c2c0fd':'#ffa48b', '#ffc6ce':'#f4bbad',
    '#2ccaca':'#fb9241', '#68a7ff':'#ff6842', '#9771ed':'#dd2043', '#ed90c7':'#fa9d82',
    '#262c4a':'#461724', '#3b3669':'#721d28', '#52487d':'#992b1d',
    '#138dbe':'#ea4e16', '#4669eb':'#e72b1a', '#943be1':'#b9003e',
    '#978ddc':'#de7772', '#b1dcf8':'#ffe0b3', '#bdfffb':'#ffffe8', '#6cd8f2':'#ffd082',
    '#7d80e1':'#ef7856', '#c8b4ff':'#ffc093', '#424584':'#8e3523',
}


def warm(paint):
    for old, new in PALETTE.items():
        paint = paint.replace(old, new)
    return paint
