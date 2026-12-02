from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from PIL import Image
from bs4 import BeautifulSoup

BASE=Path('/home/user/report_assets')
OUT=Path('/home/user/Tanmay_Basic_Portfolio_Project_Report.docx')
repo='https://github.com/thomaretanmay1/Basic-Portfolio'
source=repo+'/blob/main/portfolio-basic.html'
soup=BeautifulSoup((BASE/'portfolio-basic.html').read_text(),'html.parser')
doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.27);sec.page_height=Inches(11.69)
sec.top_margin=Inches(.75);sec.bottom_margin=Inches(.7)
sec.left_margin=sec.right_margin=Inches(.8)
sec.header_distance=sec.footer_distance=Inches(.32)
styles=doc.styles
for name in ['Normal','Body Text','List Bullet','List Number']:
 styles[name].font.name='Calibri';styles[name].font.size=Pt(10.5)
 styles[name].paragraph_format.space_after=Pt(7)
 styles[name].paragraph_format.line_spacing=1.12
for name,size,color in [('Title',36,'211B35'),('Subtitle',16,'686074'),('Heading 1',23,'322450'),('Heading 2',13,'5D4385'),('Heading 3',11,'322450')]:
 styles[name].font.name='Calibri';styles[name].font.size=Pt(size);styles[name].font.color.rgb=RGBColor.from_string(color)
 styles[name].paragraph_format.space_before=Pt(12);styles[name].paragraph_format.space_after=Pt(8)
styles['Caption'].font.size=Pt(9);styles['Caption'].font.color.rgb=RGBColor.from_string('686074')
# Running furniture and automatic page numbers.
h=sec.header.paragraphs[0];h.text='TANMAY THOMARE  /  BASIC PORTFOLIO';h.style='Caption'
f=sec.footer.paragraphs[0];f.alignment=WD_ALIGN_PARAGRAPH.RIGHT
r=f.add_run('Project report  •  ');r.font.size=Pt(8)
fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');f._p.append(fld)

def para(text,style=None):return doc.add_paragraph(text,style)
def heading(t):doc.add_heading(t,1)
def sub(t):doc.add_heading(t,2)
def bullets(items):
 for item in items:para(item,'List Bullet')
def page(title):doc.add_page_break();heading(title)
def shade(cell,color):
 pr=cell._tc.get_or_add_tcPr();el=OxmlElement('w:shd');el.set(qn('w:fill'),color);pr.append(el)
def table(head,rows,widths=None):
 t=doc.add_table(rows=1, cols=len(head));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.style='Table Grid'
 for c,txt in zip(t.rows[0].cells,head):
  c.text=txt;shade(c,'322450')
  for r in c.paragraphs[0].runs:r.font.bold=True;r.font.color.rgb=RGBColor(255,255,255)
 rep=OxmlElement('w:tblHeader');t.rows[0]._tr.get_or_add_trPr().append(rep)
 for i,row in enumerate(rows):
  cells=t.add_row().cells
  for c,txt in zip(cells,row):
   c.text=str(txt);c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   if i%2==0:shade(c,'F4F1F8')
   for p in c.paragraphs:
    p.paragraph_format.space_after=Pt(5);p.paragraph_format.space_before=Pt(5)
    for r in p.runs:r.font.size=Pt(9)
 for row in t.rows:
  pr=row._tr.get_or_add_trPr();el=OxmlElement('w:cantSplit');pr.append(el)
  if widths:
   for c,w in zip(row.cells,widths):c.width=Inches(w)
 return t

def link(label,url):
 p=doc.add_paragraph();p.paragraph_format.space_after=Pt(7)
 p.add_run(label+' ')
 hyp=OxmlElement('w:hyperlink');rid=doc.part.relate_to(url,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True);hyp.set(qn('r:id'),rid)
 r=OxmlElement('w:r');pr=OxmlElement('w:rPr');col=OxmlElement('w:color');col.set(qn('w:val'),'60429A');pr.append(col);r.append(pr);txt=OxmlElement('w:t');txt.text=url;r.append(txt);hyp.append(r);p._p.append(hyp)
 return p

def code(text):
 t=doc.add_table(rows=1,cols=1);c=t.cell(0,0);shade(c,'F1EFF5');p=c.paragraphs[0];p.paragraph_format.space_after=Pt(7);p.paragraph_format.space_before=Pt(7)
 r=p.add_run(text);r.font.name='Consolas';r.font.size=Pt(8.5)

def pic(path,width,caption):
 p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 p.add_run().add_picture(str(path),width=Inches(width))
 para(caption,'Caption')

# 1 — cover
para('WEB DEVELOPMENT  /  PROJECT REPORT','Subtitle')
para('')
doc.add_heading('Basic Portfolio',0)
para('Games, tools & progressive web apps','Subtitle')
para('A responsive, dark-themed personal portfolio for presenting creative work and starting conversations.')
para('')
table(['Project details',''],[
 ('Prepared by','Tanmay Thomare'),('Email','thomaretanmay1@gmail.com'),('Project type','Single-page front-end portfolio'),('Technologies','HTML5, CSS3 and JavaScript'),('Source file','portfolio-basic.html'),('Report date','1 December 2026')],[1.8,4.7])
para('')
link('Project repository:',repo)
sub('Abstract')
para('Basic Portfolio introduces Tanmay as a creator of browser games, useful tools, and progressive web apps. The site brings together an About section, a skills list, three project concept cards, and a demonstration contact form. Its dark palette, illustrated previews, responsive grids, and accessible navigation create a consistent experience across screen sizes. The implementation is contained in one HTML file with embedded styles, JavaScript, and SVG images, making the project straightforward to inspect and share.')
para('This report documents the public repository and its supplied screenshots. The cards are concepts rather than playable or deployable products, and the form does not deliver messages. The portfolio itself is not an installable PWA.','Caption')

# 2 — overview
page('1. Project overview')
sub('1.1 Purpose and scope')
para('The aim is to give visitors a clear introduction to Tanmay’s work without making them navigate several pages. The portfolio focuses on three interests—games, tools, and PWA apps—and uses a small set of reusable interface patterns to present them.')
sub('1.2 Objectives')
bullets(['Present the creator’s identity, interests, and contact information clearly.','Organize content with semantic HTML and working section links.','Show three distinct concept cards for a game, a utility tool, and a PWA.','Maintain a cohesive dark style across typography, navigation, cards, and forms.','Adapt the layout for mobile screens and support keyboard navigation.'])
sub('1.3 Requirements and implementation')
table(['Requirement','Implementation in the repository'],[
('Header and navigation','Creator branding; links to About, Skills, Projects, and Contact.'),
('About and skills','Introductory copy, illustration, and six numbered skill items.'),
('Three project cards','Neon Arcade, Everyday Toolkit, and Pocket Planner; each marked as a concept.'),
('Contact form','Required name, email, and message fields with associated labels.'),
('Semantic markup','30 distinct HTML element types found, including all seven requested tags.'),
('Image descriptions','Four images; every image has non-empty alt text.'),
('Footer','Copyright text and a link back to the About section.')],[1.7,4.8])
sub('1.4 Repository contents')
para('The reviewed main branch contains README.md, portfolio-basic.html, and five JPEG screenshots. There is no build configuration, database, or server application in the reviewed files. The actual entry filename in the repository is portfolio-basic.html, rather than index.html.')

# 3 — design
page('2. Interface and visual design')
sub('2.1 Page structure')
code('Header + navigation\n    ↓\nAbout / introduction + calls to action\n    ↓\nSkills / six-item toolkit\n    ↓\nProjects / three concept cards\n    ↓\nContact / email + demonstration form\n    ↓\nFooter + back-to-top link')
sub('2.2 Visual system')
para('The interface uses a near-black background and slightly lighter surfaces to separate content without heavy decoration. Purple is the main accent, while mint and peach distinguish the tool and PWA categories. System fonts avoid external font dependencies. Large headings, generous spacing, and numbered section labels guide visitors through the page.')
table(['Design token','Value / role'],[
('Background','#101014 — main page background'),('Surface','#1A1A22 — cards and form panel'),('Main text','#F5F2FA — headings and primary text'),('Secondary text','#B9B5C6 — descriptions and supporting copy'),('Accent','#C1ADFF — links, buttons, and emphasis'),('Category accents','#A4E2C8 for tools; #FFB487 for PWA content')],[1.8,4.7])
sub('2.3 Responsive behavior')
bullets(['Wide screens use side-by-side introduction and contact layouts, with three project columns.','At 760px and below, major grids become single-column and navigation wraps. The introduction image moves above the text.','Skills use two columns on smaller screens and one column at 400px and below.','A 761–1000px breakpoint adjusts introduction proportions and card padding.'])
sub('2.4 Interaction and accessibility')
para('The code provides a skip link, labelled navigation, visible keyboard focus, explicit field labels, descriptive image alternatives, and a polite live region for form feedback. Reduced-motion preferences disable smooth scrolling and decorative transitions. These features support accessibility, but do not by themselves establish full WCAG conformance.')

# 4 — implementation
page('3. Technical implementation')
sub('3.1 Technology and architecture')
para('HTML provides the structure, CSS controls presentation and responsive layouts, and JavaScript handles the form’s demonstration feedback. The main application is a static page; no framework or package installation is required. Images are embedded as SVG data URLs rather than fetched from a separate image service.')
sub('3.2 HTML and CSS')
para('Semantic elements such as header, nav, main, section, article, form, and footer describe each part of the page. Internal links use matching section IDs. CSS custom properties keep colors consistent, Grid handles the main layouts, and Flexbox aligns controls and card content. Hover and focus states are defined for links, buttons, cards, and text fields.')
sub('3.3 Form behavior')
para('Native HTML constraints require all three fields, apply email-format checking, and limit input lengths to 100 characters for name, 254 for email, and 5,000 for message. When the browser accepts the entries, the application handler stops submission and displays a status message.')
code("const form = document.getElementById('contact-form');\nform.addEventListener('submit', function (event) {\n  event.preventDefault();\n  document.getElementById('form-status').textContent =\n    'Everything looks good! This is only a demo, so please email me to get in touch.';\n});")
para('Application handler excerpt from portfolio-basic.html. No message-delivery backend is implemented.','Caption')
sub('3.4 Running the project')
bullets(['Download or clone the repository, then open portfolio-basic.html in a modern browser.','For a local web server, run python -m http.server 8000 in the project folder and visit http://localhost:8000/portfolio-basic.html.','For root-page static hosting, rename or copy the entry file to index.html, or configure the host to use the existing filename.'])
sub('3.5 Source portability note')
para('The committed HTML contains a Cloudflare email-protection URL and challenge-related script markup. These are hosting artifacts, not portfolio features. Before deployment, restore a normal mailto link for the intended contact address and remove unrelated injected markup. The source review did not verify email-link behavior on an independent host.')

# 5 — screenshots
files=sorted(BASE.glob('*.jpg'))
page('4. Screenshots: wide layouts')
para('The following screenshots were supplied in the project repository. They show the interface at the time of capture, rather than a newly executed browser test.')
pic(files[1],5.7,'Figure 1. Wide-layout introduction, primary actions, and browser-themed illustration.')
pic(files[2],5.7,'Figure 2. Skills section with six numbered toolkit items.')
pic(files[3],5.7,'Figure 3. The three concept cards: game, tool, and PWA.')

# 6 — screenshots
page('5. Screenshots: page and mobile view')
para('The mobile screenshot places the hero illustration above the introduction, while the full-page capture shows the complete sequence of sections and the contact form.')
t=doc.add_table(rows=1,cols=2);t.alignment=WD_TABLE_ALIGNMENT.CENTER
for cell,path,w in [(t.cell(0,0),files[0],2.65),(t.cell(0,1),files[4],2.12)]:
 p=cell.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.add_run().add_picture(str(path),width=Inches(w))
 p=cell.add_paragraph('Figure 4. Mobile introduction.' if path==files[0] else 'Figure 5. Full-page overview.');p.style='Caption'
sub('Observed presentation')
para('The captures show consistent dark surfaces, rounded panels, clear section spacing, and matching illustrations. Screenshot evidence supports the intended layout, but cannot confirm keyboard behavior, browser validation, or screen-reader output.')

# 7 — review
page('6. Verification and limitations')
para('Verification for this report consisted of parsing the repository HTML, reviewing CSS and JavaScript, and inspecting the supplied screenshots. No live cross-browser, assistive-technology, or delivery test was performed.')
# Real static checks against repo source.
ids={x.get('id') for x in soup.select('[id]')}
anchors=[x.get('href') for x in soup.select('a[href^="#"]')]
assert all(a[1:] in ids for a in anchors)
assert len(soup.select('article'))==3
assert all(x.get('alt','').strip() for x in soup.select('img'))
table(['Check','Finding','Evidence / status'],[
('Required structure','All required semantic tags are present.','Passed: static inspection'),
('Project count','Exactly three article cards.','Passed: HTML parsing'),
('Image alternatives','Four images, all with non-empty alt text.','Passed: HTML parsing'),
('Section navigation','Every fragment link has a matching ID.','Passed: HTML parsing'),
('Form constraints','Required flags, email type, and length limits are present.','Confirmed in source; not browser-tested'),
('Responsive rules','760px and 400px rules; wide and mobile screenshots supplied.','Source and screenshot evidence'),
('Accessible feedback','Status region, labels, skip link, and focus styling present.','Confirmed in source; user testing pending'),
('Email contact','Cloudflare-protected URL is committed instead of a mailto link.','Needs deployment cleanup'),
('Message delivery','Handler prevents submission; no backend is present.','Demo only, by design'),
('PWA installation','No manifest or service-worker registration found.','Not an installable PWA')],[1.35,3.05,2.1])
sub('Recommended browser checks')
bullets(['Test navigation and layout at phone, tablet, and desktop widths, including 320px and 200% zoom.','Use only the keyboard to reach links and fields; confirm focus visibility and logical order.','Submit empty fields, an invalid email, and valid sample values; verify feedback and no delivery.','Test the cleaned email link on the deployment host and check the browser console for errors.'])

# 8 — conclusion
page('7. Outcome and future scope')
sub('7.1 Project outcome')
para('Basic Portfolio provides a focused front-end showcase for Tanmay’s interests in games, tools, and PWA apps. It fulfills the requested single-page structure with a header, navigation, About section, skills list, three project cards, a contact form, and a footer. Its main strengths are consistent styling, clear content hierarchy, portable illustrations, and explicit labelling of unfinished concepts.')
sub('7.2 Current limitations')
bullets(['The three featured products are concept previews, not live applications.','The contact form validates inputs but does not send or store messages.','The portfolio does not implement PWA installation or offline functionality.','The reviewed repository needs email-link and hosting-artifact cleanup before a clean independent deployment.','Accessibility, performance, and browser compatibility have not been comprehensively audited.'])
sub('7.3 Future improvements')
bullets(['Replace concept content with real screenshots, repository links, and playable or usable demos.','Add a secure contact endpoint with server-side validation, spam controls, and clear privacy information.','If the portfolio itself should become a PWA, add a manifest, icons, an appropriate service worker, and HTTPS hosting.','Separate styles and scripts into named files as the project grows, and document setup in README.md.','Deploy with a clear entry page, then run browser, accessibility, and performance checks.'])
sub('7.4 Conclusion')
para('The project shows how a small set of web technologies can create a polished personal portfolio. It gives Tanmay a clear starting point for presenting future releases while keeping the current scope honest: a responsive showcase with demonstration content, not a complete product platform.')
sub('References and source basis')
link('Repository and README:',repo)
link('Reviewed source:',source)
para('Screenshot evidence: the five Screenshot_2026-12-01 JPEG files in the repository’s main branch. Reviewed on 1 December 2026. Implementation claims in this report are based on these project materials and static inspection, not assumed production behavior.','Caption')

doc.core_properties.title='Basic Portfolio — Project Report'
doc.core_properties.author='Tanmay Thomare'
doc.core_properties.subject='HTML, CSS and JavaScript portfolio project documentation'
doc.core_properties.keywords='portfolio, games, tools, PWA, Tanmay'
doc.save(OUT)
print(OUT)
