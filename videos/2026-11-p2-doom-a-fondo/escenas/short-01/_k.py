"""Short vertical (1080x1920): RDJ busca a Doom en Marvel Rivals."""
from esc_largo._k import RIV, RET, ESTADO, _n, frame, f

BOX = (0, 560, 1080, 800)


def tag(s, k, at, out=None):
    _n[0] += 1
    txt, col = ESTADO[k]
    s.sello(f"tag{_n[0]}", txt, 250, 330, at, color=col, rot=-5, size=46, out=out)
    return s


def still(s, name, iid, box, at, kb=None, frm="R", label=None, pos="50% 50%", scale=1.12, x=0, y=0, rot=0):
    l, t, w, h = box
    s.img(name, f(iid), l, t, w, h, at, frm=frm, pos=pos, label=label, rot=rot)
    if kb:
        s.kenburns(name, at + 0.2, kb, scale=scale, x=x, y=y)
    return s


def tv(s, name, tin, at, dur, box=BOX, src=RIV, tag_txt=None, frm="B", slam=False, pos="50% 50%"):
    l, t, w, h = box
    s.video(name, src, tin, at, dur, l, t, w, h, tag=tag_txt, frm=frm, slam=slam, pos=pos)
    return s


def clipsc(S, i, bg="tinta", enter="cut", pos="47% 50%"):
    c = S.clip(i)
    s = S.scene(c["start"] - 0.25, bg=bg, enter=enter)
    d = c["end"] - c["start"]
    for k, (ft, at) in enumerate([(c["in"] + 0.05, s.start + 0.02), (c["in"] + d - 0.08, None)]):
        s.panel(f"f{k}{i}", f'<img src="assets/img/{frame(ft, c["src"])}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}" />', *BOX, "tinta", 0, at, "B", sfx=False)
    s.js.append(f'tl.fromTo(q("#{s.id(f"f1{i}")}"), {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.01 }}, {s.T(c["end"] - 0.02)});')
    s.video(f"clip{i}", c["src"], c["in"], c["start"], d, *BOX, tag="THE GAME AWARDS", frm="B", slam=False, bg="transparent", pos=pos)
    return s, c
