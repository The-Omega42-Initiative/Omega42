"""Run from release checkout root. Uses Pandoc 3.1.11.1 and native MathML."""
import hashlib,re,subprocess
from pathlib import Path
src=Path('records/papers/drafts/OMEGA42-P0117.md').read_bytes()
s=subprocess.check_output(['pandoc','-f','markdown+pipe_tables+tex_math_dollars','-t','html5','--mathml','--wrap=none'],input=src).decode()
assert '$' not in s and s.count('<table')==9
s=s.split('</p>',2)[2]
s=re.sub(r'<colgroup>.*?</colgroup>','',s,flags=re.S)
s=re.sub(r'<table[^>]*>','<div class="scroll" tabindex="0" role="region" aria-label="Scrollable data table"><table>',s).replace('</table>','</table></div>')
s=s.replace('<p><math display="block"', '<p class="scroll" tabindex="0"><math display="block"')
s=s.replace('href="https://the-omega42-initiative.github.io/Omega42/assets/','href="assets/')  # relative links, so the site checks see them
head="""<!--{"title":"The Record and the Second Witness","desc":"Can an unread letter change a quantum experiment? Explore Wigner’s Friend, the limits of copying and the Fibonacci model in three Omega42 readings.","nav":"research-center"}-->
<!-- P0117 source SHA-256 HASH -->
<style>
.witness {overflow-wrap:anywhere;max-width:46rem;margin:auto;line-height:1.7}
.witness h2,.witness h3{scroll-margin-top:6rem;margin:2em 0 .55em}
.witness h2{border-top:1px solid #9d958577;padding-top:.85em}
.witness h3{font-size:1.26rem}
.witness p,.witness ol{margin:1em 0}
.witness .scroll{overflow-x:auto;padding-block:.45rem}
.witness .scroll math[display=block]{width:max-content;min-width:100%;margin:.4rem 0}
.witness table{min-width:34rem;overflow-wrap:normal;word-break:normal;font-variant-numeric:tabular-nums}
.witness th,.witness td{padding:.7rem .55rem;vertical-align:top}
.witness tr:nth-child(even){background:#77887710}
.witness li{margin-bottom:.6rem}
.witness .jump{display:flex;gap:.45rem 1.1rem;flex-wrap:wrap;padding:1em 0}
.witness .jump a{font-size:.94rem;font-weight:600}
@media print{.witness .jump,.witness .ctas{display:none}.witness .scroll{overflow:visible}.witness tr,.witness math{break-inside:avoid}.witness h2,.witness h3{break-after:avoid}.witness table{font-size:9pt}}
</style>
<article class="witness" id="witness">
<div class="eyebrow">Ω42 · Mathematical physics · P0117 · Draft 0.4 · 1 January 2027</div>
<h1>The Record and the <em>Second Witness</em></h1>
<p class="lede">What survives a quantum measurement?</p>
<nav class="jump" aria-label="Jump to a section"><a href="#the-unopened-letter">The story</a><a href="#the-same-28-records-in-two-different-places">28 copies</a><a href="#how-far-the-fibonacci-structure-takes-us">Fibonacci model</a><a href="#what-the-sr-cas-run-established">Review</a><a href="#what-survives-the-test">Conclusion</a><a href="#the-source-papers">Source papers</a></nav>"""
foot="""<div class="ctas"><a class="btn" href="papers/OMEGA42-P0117.md" download>Download the paper (Markdown)</a><a href="research-center.html#research-library">Research Library</a><a href="#witness">Back to top</a></div></article>"""
Path('site/pages/wigners-friend.html').write_text(head.replace('HASH',hashlib.sha256(src).hexdigest())+s+foot+'\n')
