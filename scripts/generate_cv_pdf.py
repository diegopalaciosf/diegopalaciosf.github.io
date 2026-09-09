#!/usr/bin/env python3
"""Generate Diego Palacios CV PDF from current website content (September 2026)."""

from fpdf import FPDF

OUT = "/Users/diegopalacios/Documents/GitHub/diegopalaciosf.github.io/files/CV_english_September2026.pdf"
FONT = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


class CV(FPDF):
    def footer(self):
        self.set_y(-12)
        self.set_font("Body", "", 8)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, f"{self.page_no()}", align="C")

    def h1(self, text):
        self.set_x(self.l_margin)
        self.set_font("Heading", "B", 16)
        self.set_text_color(26, 36, 34)
        self.multi_cell(0, 7, text)
        self.ln(1)

    def contact(self, text):
        self.set_x(self.l_margin)
        self.set_font("Body", "", 9)
        self.set_text_color(70, 70, 70)
        self.multi_cell(0, 4.5, text)
        self.ln(2)

    def section(self, title):
        self.ln(2)
        self.set_x(self.l_margin)
        self.set_font("Heading", "B", 11)
        self.set_text_color(15, 107, 107)
        self.multi_cell(0, 6, title)
        self.set_draw_color(200, 221, 216)
        y = self.get_y()
        self.line(self.l_margin, y, self.w - self.r_margin, y)
        self.ln(3)
        self.set_text_color(26, 36, 34)

    def sub(self, title):
        self.set_x(self.l_margin)
        self.set_font("Heading", "B", 10)
        self.set_text_color(26, 36, 34)
        self.multi_cell(0, 5, title)
        self.ln(1)

    def body(self, text):
        self.set_x(self.l_margin)
        self.set_font("Body", "", 9)
        self.set_text_color(26, 36, 34)
        self.multi_cell(0, 4.2, text)
        self.ln(1.2)

    def bullet(self, text):
        self.set_x(self.l_margin)
        self.set_font("Body", "", 9)
        self.set_text_color(26, 36, 34)
        self.multi_cell(0, 4.2, f"• {text}")
        self.ln(0.8)

    def numbered(self, n, text):
        self.set_x(self.l_margin)
        self.set_font("Body", "", 9)
        self.set_text_color(26, 36, 34)
        self.multi_cell(0, 4.2, f"{n}. {text}")
        self.ln(0.8)


pdf = CV(format="A4")
pdf.set_auto_page_break(auto=True, margin=14)
pdf.add_font("Body", "", FONT)
pdf.add_font("Heading", "B", FONT_BOLD)
pdf.add_page()
pdf.set_margins(12, 12, 12)
pdf.set_x(12)

pdf.h1("Diego Palacios, PhD")
pdf.set_x(pdf.l_margin)
pdf.set_font("Heading", "B", 10)
pdf.multi_cell(0, 5, "Associate Professor, Society and Health Research Center, Universidad Mayor, Chile")
pdf.contact(
    "diego.palacios@umayor.cl | +56 9 3769 4918 | github.com/diegopalaciosf\n"
    "CV updated: September 2026 | https://diegopalaciosf.github.io"
)

pdf.section("Profile")
pdf.body(
    "Experienced social scientist specializing in adolescent peer networks, prosociality, "
    "substance use, and mental health. Skilled in R and advanced network analysis methods (SAOM, ERGM)."
)

pdf.section("Research Areas")
pdf.bullet(
    "Peer relations, adolescence, social network analysis, prosociality, aggression, "
    "coauthorship networks, friendships, peer influence, substance use, mental health"
)

pdf.section("Other Affiliations")
pdf.bullet("Early Career Researcher, Millennium Nucleus for the Evaluation and Analysis of Drug Policies (nDP)")
pdf.bullet("Early Career Researcher, Millennium Nucleus on Sociomedicine (SocioMed)")
pdf.bullet("Board Member / Secretary, Chilean Society for Social Network Science (CHISOCNET)")
pdf.bullet("Member, International Network for Social Network Analysis (INSNA)")
pdf.bullet("Member, James Coleman Association (ICS)")

pdf.section("Education")
pdf.bullet("PhD in Sociology, University of Groningen, The Netherlands (2016–2020)")
pdf.bullet("Master of Educational Psychology, Pontificia Universidad Católica de Chile, Santiago, Chile (2011–2013)")
pdf.bullet("Degree in Sociology, Pontificia Universidad Católica de Chile, Santiago, Chile (2005–2010)")

pdf.section("Professional Experience")
pdf.bullet("Associate Professor, Society and Health Research Center, Universidad Mayor, Chile (2025–Present)")
pdf.bullet("Assistant Professor, Society and Health Research Center, Universidad Mayor, Chile (2021–2025)")
pdf.bullet("Research Assistant, MIDE UC, Pontificia Universidad Católica de Chile (2013–2016)")
pdf.bullet("Research Assistant, CEIS Maristas (2009)")

pdf.section("Prizes & Scholarships")
pdf.bullet("PhD internship scholarship, Centre for Social Conflict and Cohesion Studies (Chile) (2019)")
pdf.bullet("PhD scholarship, University of Groningen (2016–2020)")
pdf.bullet("PhD scholarship (BECAS CHILE), ANID (2016–2020)")

pdf.section("Publications")
pubs = [
    "Palacios, D., Chávez, D. V., Espinoza, A. K., Gonzalez, M., Veenstra, R., Laninga-Wijnen, L., & Román, F. (2026). Who Is Seen as a Drinker or Smoker? Peer-Perceived and Self-Reported Substance Use in Adolescent Friendship and Popularity Networks. Merrill-Palmer Quarterly, 71(3), 327–359.",
    "González-Loyola, M., Palacios, D., & Veenstra, R. (2026). Who Fancies Whom? Investigating Adolescent Romantic Interests. Journal of Social and Personal Relationships. doi:10.1177/02654075261460936",
    "Dinamarca-Aravena, K., Rocha-Jimenez, T., Silva-Gallardo, C. P., Palacios-Farías, D., & Castillo-Carniglia, A. (2026). Parents' perceptions of substance use prevention programs for adolescents in private schools in Chile: a qualitative study. Substance Abuse Treatment, Prevention, and Policy, 21(1), 4. doi:10.1186/s13011-025-00686-2",
    "Palacios, D., Román Mella, F., Beneventi Balocchi, F., & Castillo-Carniglia, Á. (2025). Friendship networks in the classroom: Is alcohol use important for choosing friends among adolescents? Journal of Substance Use, 1–8. doi:10.1080/14659891.2025.2566635",
    "Montoya, M. F., Tornero, B., Palacios, D., & Morrison, F. J. (2025). Linking Self-Regulation Scaffolding to Early Math Achievement: Evidence from Chilean Preschools. Education Sciences, 15(11), 1426. doi:10.3390/educsci15111426",
    "Chávez, D., Palacios, D., Laninga-Wijnen, L., Salmivalli, C., Garandeau, C., Berger, C., & Luengo Kanacri, B. (2025). Do Adolescents Adopt the Prosocial Behaviors of the Classmates They Like? A Social Network Analysis on Prosocial Contagion. Journal of Youth and Adolescence, 54, 17–31. doi:10.1007/s10964-024-02037-z",
    "Palacios, D., Berger, C., Kanacri, B. P. L., Huisman, M., & Veenstra, R. (2024). The role of academic performance, prosocial behaviour and friendships on adolescents' preferred studying partners: A longitudinal social network analysis. British Journal of Educational Psychology, 94(3), 681–699. doi:10.1111/bjep.12675",
    "Ortega, L., Guzmán-Valenzuela, C., Montero, M., Palacios, D., & Ortiz Ruiz, F. (2024). Looking beyond representation: Gender inequities in research attrition, output, leadership, and collaboration in Chilean Education Researchers' career trajectories. Diversity in Higher Education, 18, 709–723. doi:10.1037/dhe0000617",
    "Palacios, D., Caldaroni, S., Berger, C., Di Tata, D., & Barrera, D. (2024). Adolescent Depressive Symptoms and Peer Dynamics: Distorted Perceptions in Liking and Disliking Networks. Behavioral Sciences, 14(11), 1110. doi:10.3390/bs14111110",
    "Ortega, L., Manaut, C., Palacios, D., & Martínez, M. V. (2023). Patrones y Predictores de Colaboración Docente: Un Estudio Mixto en Escuelas Chilenas. REICE. Revista Iberoamericana sobre Calidad, Eficacia y Cambio en Educación, 21(1), 65–85. doi:10.15366/reice2023.21.1.004",
    "Palacios, D., & Berger, C. (2022). Influencia de los Amigos en el Rendimiento Académico entre Adolescentes Tempranos: El Rol del Estatus Social. Psykhe, 31(1), 1–14. doi:10.7764/psykhe.2019.21811",
    "Guzmán-Valenzuela, C., Tagle, A. R.-M., & Palacios, D. (2022). Celebrating Higher Education's 50 years: trends, absences, and opportunities. Higher Education, 84, 1183–1206. doi:10.1007/s10734-022-00924-7",
    "Villalobos, C., Queupil, J. P., & Palacios, D. (2022). Interacciones académicas en un espacio mercantilizado: Redes de co-autoría en investigaciones sobre política educativa en Chile (1990–2019). Redes: revista hispana para el análisis de redes sociales, 33(1), 76–91. doi:10.5565/rev/redes.945",
    "Palacios, D., Dijkstra, J. K., Berger, C., Huisman, M., & Veenstra, R. (2022). Disentangling dyadic and reputational perceptions of prosociality, aggression, and popularity in explaining friendship networks in early adolescence. Social Development, 31(3), 699–714. doi:10.1111/sode.12565",
    "Chávez, D., Palacios, D., Luengo-Kanacri, B. P., Berger, C., & Jiménez-Moya, G. (2021). The role of perspective-taking and low social class prejudice on cross-ethnic friendship formation. New Directions for Child and Adolescent Development, 2021(176), 61–79. doi:10.1002/cad.20403",
    "Palacios, D., Dijkstra, J. K., Villalobos, C., Treviño, E., Berger, C., Huisman, M., & Veenstra, R. (2019). Classroom ability composition and the role of academic performance and school misconduct in the formation of academic and friendship networks. Journal of School Psychology, 74, 58–73. doi:10.1016/j.jsp.2019.05.006",
    "Palacios, D., Berger, C., Luengo-Kanacri, B. P., Veenstra, R., & Dijkstra, J. K. (2019). The interplay of adolescents' aggression and victimization with friendship and antipathy networks within an educational prosocial intervention. Journal of Youth and Adolescence, 48(10), 2005–2022. doi:10.1007/s10964-019-01105-z",
    "Berger, C., Gremmen, M. C., Palacios, D., & Franco, E. (2019). Would you be my friend?: Friendship selection and contagion processes of early adolescents who experience victimization. The Journal of Early Adolescence, 39(9), 1286–1310. doi:10.1177/0272431618824753",
    "Taut, S., Jiménez, D., Puente-Duran, S., Palacios, D., Godoy, M. I., & Manzi, J. (2019). Evaluating the quality of teaching: can there be valid differentiation in the middle of the performance distribution? School Effectiveness and School Improvement, 30(3), 328–348. doi:10.1080/09243453.2018.1510842",
    "Taut, S., Valencia, E., Palacios, D., Santelices, M. V., Jiménez, D., & Manzi, J. (2016). Teacher performance and student learning: linking evidence from two national assessment programmes. Assessment in Education: Principles, Policy and Practice, 23(1), 53–74. doi:10.1080/0969594X.2014.961406",
    "Palacios, D., & Berger, C. (2016). What is popular? Distinguishing bullying and aggression as status correlates within specific peer normative contexts. Psicologia: Reflexão e Crítica, 29, 10. doi:10.1186/s41155-016-0031-y",
    "Palacios, D., & Villalobos, C. (2016). Redes académicas al interior de las escuelas chilenas: Un estudio exploratorio utilizando Modelos Exponenciales de Grafos Aleatorios (ERGM). Redes. Revista hispana para el análisis de redes sociales, 27(2), 33–44. doi:10.5565/rev/redes.631",
    "Castillo, J. C., Palacios, D., Joignant, A., & Tham, M. (2015). Inequality, distributive justice and political participation: An analysis of the case of Chile. Bulletin of Latin American Research, 34(4), 486–502. doi:10.1111/blar.12369",
    "Palacios, D., & Berger, C. (2015). Are good students desirable friends? Evidence for friendship selection among elementary students? Estudios de Psicología, 36(2), 496–508. doi:10.1080/02109395.2015.1028729",
    "Berger, C., & Palacios, D. (2014). Associations between prosocial behavior, Machiavellianism, and social status: Effects of peer norms and classroom social contexts. Journal of Latino-Latin American Studies, 6(1), 19–30. doi:10.18085/llas.6.1.h0728270l7533862",
]
for i, p in enumerate(pubs, 1):
    pdf.numbered(i, p)

pdf.section("Book Chapters")
chapters = [
    "Chávez, D., Palacios, D., Luengo-Kanacri, B. P., & Berger, C. (2023). Están segregados los estudiantes inmigrantes? Aplicaciones de amistad e integración de estudiantes inmigrantes en Chile (pp. 375–392). In A. Espinosa-Rada & F. Ortiz (Eds.), Redes Sociales: teoría, métodos y aplicaciones en América Latina. Madrid: CIS. ISBN: 978-84-7476-906-7.",
    "Palacios, D., Villalobos, C., Berger, C., & Treviño, E. (2023). Mapeando el uso del análisis de redes sociales en estudios empíricos de América Latina: tendencias, aportes y desafíos (pp. 417–442). In A. Espinosa-Rada & F. Ortiz (Eds.), Redes Sociales: teoría, métodos y aplicaciones en América Latina. Madrid: CIS. ISBN: 978-84-7476-906-7.",
    "Luengo-Kanacri, B. P., Caprara, V., Manzi, J., & Palacios, D. (2022). Ciudadanía para la democracia: participación ciudadana, creencias prosociales y formación religiosa en universitarios chilenos (pp. 347–381). In R. Mardones (Ed.), Educación Ciudadana y Enseñanza Católica: La Fraternidad Como Desiderátum. Santiago, Chile: Ediciones UC. ISBN: 978-956-143-013-6.",
    "Marinovic, A., Luengo-Kanacri, B. P., & Palacios, D. (2021). Promoviendo la participación prosocial y ciudadana en redes personales en el contexto de intervenciones escolares en Chile (pp. 535–568). In C. Villalobos, M. J. Morel & E. Treviño (Eds.), Ciudadanía. Educación y Juventudes. Santiago, Chile: Ediciones UC. ISBN: 978-956-14-2882-9.",
]
for i, c in enumerate(chapters, 1):
    pdf.numbered(i, c)

pdf.section("Selected Conference Presentations")
talks = [
    "Palacios, D., Espinoza, A. K., González, M., Chávez, D., Román, F., Laninga-Wijnen, L., & Veenstra, R. (2025). Peer-Perceived Substance Use Association with Adolescents' Friendship and Popularity Networks. SUNBELT Conference, Paris, France.",
    "Villalobos, C., Palacios, D., & Wyman, I. (2025). Exploring Philanthropy in Chilean Schools and the Education System: An Exploratory Quantitative Analysis. SUNBELT Conference, Paris, France.",
    "Palacios, D., Chavez, D., & Gonzalez, M. (2024). Moderating effect of susceptibility to peer pressure and depression on the socialization of substance use onset. SUNBELT Conference, Edinburgh, Scotland.",
    "Montalva, N., & Palacios, D. (2023). Typologies of filiation, marriage, and economic dependency networks in Chilean households. SUNBELT Conference, Portland, USA.",
    "Espinosa-Rada, A., & Palacios, D. (2022). Diagnostics for signed networks using stochastic actor-oriented models. SUNBELT Conference, Cairns, Australia.",
    "Luengo-Kanacri, P., Jiménez-Moya, G., Berger, C., & Palacios, D. (2022). Promoting interpersonal social cohesion through a school-based prosocial intervention. ISSBD, Rhodes, Greece.",
    "Palacios, D., Luengo-Kanacri, P., Berger, C., Dijkstra, J. K., & Veenstra, R. (2019). Investigating the interplay between friendship, rejection, aggression, and victimization networks. SRCD, Baltimore, USA.",
    "Palacios, D., Villalobos, C., Dijkstra, J. K., Treviño, E., & Veenstra, R. (2018). The co-evolution of friendship and academic networks in effective-inclusive schools. SUNBELT Conference, Utrecht, The Netherlands.",
]
for i, t in enumerate(talks, 1):
    pdf.numbered(i, t)
pdf.body("Full list: https://diegopalaciosf.github.io/presentations/")

pdf.section("Teaching Courses")
for t in [
    "Research Seminar, PhD, Public Policy Program, Universidad Mayor, Chile (2026)",
    "Thesis Seminar, Undergraduate, Education Department, Universidad Mayor, Chile (2026)",
    "Research Seminar, PhD, Public Policy Program, Universidad Mayor, Chile (2025)",
    "Thesis Seminar, Undergraduate, Education Department, Universidad Mayor, Chile (2025)",
    "Mixed Methods, PhD, Public Policy Program, Universidad Mayor, Chile (2024)",
    "Quantitative Methods, Undergraduate, Psychology Department, Universidad Mayor, Chile (2024)",
    "Research Seminar, PhD, Public Policy Program, Universidad Mayor, Chile (2024)",
    "Research Methods, Undergraduate, Psychology Department, Universidad Mayor, Chile (2023)",
    "Quantitative Methods, Undergraduate, Psychology Department, Universidad Mayor, Chile (2023)",
    "Society and Health, PhD, Public Policy Program, Universidad Mayor, Chile (2022)",
    "Research Methods, Undergraduate, Psychology Department, Universidad Mayor, Chile (2022)",
    "Philosophy of Science, Undergraduate, Psychology Department, Universidad Mayor, Chile (2022)",
    "Social Network Analysis, Undergraduate, Institute of Sociology, Pontificia Universidad Católica de Chile, Chile (2021)",
]:
    pdf.bullet(t)

pdf.section("Workshops (Given)")
for t in [
    "Quantitative Methods, Pre-Congress Course, Universidad de los Andes, Chile (2026)",
    "Introduction to Social Network Analysis, I CHISOCNET Workshop, Pontificia Universidad Católica de Chile, Chile (2024)",
    "Network Visualization, I CHISOCNET Workshop, Pontificia Universidad Católica de Chile, Chile (2024)",
    "Stochastic Actor-Oriented Models (SAOM/RSiena), I CHISOCNET Workshop, Pontificia Universidad Católica de Chile, Chile (2024)",
    "Exponential Random Graph Models (ERGM), I Chilean Social Network Conference (CHISOCNET), Universidad Mayor, Chile (2023)",
    "Stochastic Actor-Oriented Models (SAOM/RSiena), I Chilean Social Network Conference (CHISOCNET), Universidad Mayor, Chile (2023)",
]:
    pdf.bullet(t)

pdf.section("Advising & Mentoring")
pdf.sub("Doctoral Theses")
pdf.bullet('Ana Karen Espinoza (Supervisor), PhD in Public Policy, Universidad Mayor, Chile: "Conditions and reasons for pregnancy in Chile" (2025–present)')
pdf.bullet('Melissa Gonzalez (Co-supervisor), PhD in Sociology, University of Groningen, The Netherlands: "Romantic networks and substance use in adolescence" (2024–present)')
pdf.sub("Master's Theses")
pdf.bullet("Francisca Droguett (Co-supervisor), Master's in Psychology, Universidad de la Frontera, Chile (2024–2026)")
pdf.bullet("Fernanda San Martín (Co-supervisor), Master's in Psychology, Universidad de la Frontera, Chile (2023–2025)")
pdf.sub("Undergraduate Theses")
pdf.bullet("Claudio Aycaguer (Supervisor), Sociology degree, Universidad Mayor, Chile (2025)")
pdf.bullet("Julio Fuentes (Supervisor), Sociology degree, Universidad Mayor, Chile (2024)")
pdf.sub("PhD Internships")
pdf.bullet("Virginia Barrero Toncel, PhD in Psychology and Social Neurosciences, Sapienza Università di Roma, Italy (host supervisor; Aug–Oct 2026)")
pdf.bullet("Matías Montero, PhD in Education, University of Oxford, United Kingdom (2026)")
pdf.bullet("Silvia Caldaroni, PhD in Psychology, La Sapienza University of Rome, Italy (2024)")
pdf.sub("Internships")
pdf.bullet("Ricardo Sánchez, Master's in Medical Technology, Universidad Mayor, Chile (2026)")
pdf.sub("Practicum")
pdf.bullet("Songyao Wang (Supervisor with N. Miranda), Columbia University, M.P.H. (Epidemiology), APEx social movements data harmonization (2026)")
pdf.bullet("Mahima Agrawal (Supervisor with N. Miranda), Columbia University, M.P.H. (2025)")
pdf.bullet("Zeqian Li (Supervisor with N. Montalva), Columbia University, M.P.H. (2024)")
pdf.bullet("Andy Turner (Supervisor with N. Montalva), Columbia University, M.P.H. (2023)")
pdf.bullet("Jonah Rodgers (Supervisor), Columbia University, Vagelos College of Physicians & Surgeons (2022)")
pdf.bullet("Neha Parate (Supervisor with B. Jara), Columbia University, M.P.H. (2022)")

pdf.section("Research Projects")
pdf.sub("As Principal Investigator")
pdf.bullet("Help, I Need Somebody: Apoyo y Exclusión entre estudiantes como factores protectores de la depresión escolar. Fondo Puente Universidad Mayor (2026). With Román, F., & Domínguez, K. approx. USD 3,000")
pdf.bullet("Dejándose llevar por las impresiones: Redes del consumo percibido de sustancias en pares y relaciones de amistad en la adolescencia. Intramural funding, nDP (2024). With Román, F. approx. USD 4,000")
pdf.bullet("It takes two for substance use: Peer mechanisms in adolescents' substance use. FONDECYT Iniciación 11230902 (ANID) (2023–2025). approx. USD 60,000")
pdf.bullet("Redes de amistad en el grupo curso: Está el consumo de sustancias asociado con la selección de amistades? Intramural funding, nDP (2023–2024). With Román, F. approx. USD 4,000")
pdf.sub("As Co-Investigator")
pdf.bullet("El rol de la seguridad psicológica en las dinámicas de violencia y convivencia escolar: Un enfoque multinivel para la promoción de una cultura del cuidado. FONDECYT Regular 1260528 (2026–2029). PI: Christian Berger. CLP 210,100,000 (approx. USD 210,000)")
pdf.bullet("Un Modelo para Promover y Estudiar Comportamientos Prosociales y Cohesión Social en Contextos Educativos. Maxi COES (2024–2025). PI: Luengo, P. approx. USD 35,000")
pdf.bullet("Filantropía en el sistema escolar chileno. Privatización, gobernanza y política educativa en la era del filantrocapitalismo. FONDECYT Regular 1230358 (2023–2026). PI: Villalobos, C. approx. USD 155,000")
pdf.bullet("Redes de co-patrocinio legislativo en iniciativas de ley sobre drogas y sustancias en Chile. Intramural funding, SocioMed (2023–2024). PI: Cabezas, J. approx. USD 4,000")
pdf.bullet("Juntos... y revueltos?: Tipología de la estructura social de las redes de filiación, matrimonio y dependencia económica en las viviendas de Chile. Intramural funding, SocioMed (2023–2024). PI: Montalva, N. approx. USD 4,000")

pdf.section("Service and Editorial Roles")
pdf.sub("Editorial Board")
pdf.bullet("Merrill-Palmer Quarterly")
pdf.sub("Journal Reviewer")
pdf.body(
    "Child Development; Social Development; Journal of Adolescence; Developmental Psychology; "
    "PLOS ONE; International Journal of Educational Research; Children and Youth Services Review; "
    "Psicologia: Reflexão e Crítica; REDES; Frontiers in Education; Higher Education; "
    "British Journal of Educational Psychology"
)
pdf.sub("Special Issue Editor")
pdf.bullet("Guest Editor, Revista Latinoamericana de Redes Sociales (AWARI), I CHISOCNET Conference (2024)")
pdf.sub("Grant Reviewer")
pdf.bullet("European Research Council (ERC), Starting Grant (2024)")
pdf.bullet("ANID (Chile), FONDECYT Iniciación (2019, 2020, 2024)")

pdf.section("Software Skills")
pdf.bullet("Statistical analyses: R, MPLUS, HLM")
pdf.bullet("Social network analyses: RSiena, PNet, UCINET")
pdf.bullet("Others: RMarkdown, Sweave")

pdf.section("Language Skills")
pdf.bullet("Spanish (native)")
pdf.bullet("English (advanced)")

pdf.section("Research Profile")
pdf.bullet("Google Scholar: https://scholar.google.com/citations?user=0rPpfrsAAAAJ&hl=en")
pdf.bullet("ORCID: https://orcid.org/0000-0001-6840-0068")
pdf.bullet("ResearchGate: https://www.researchgate.net/profile/Diego-Palacios-13")
pdf.bullet("Website: https://diegopalaciosf.github.io")
pdf.bullet("GitHub: https://github.com/diegopalaciosf")

pdf.section("Referees")
pdf.bullet("René Veenstra, PhD, Professor of Sociology, University of Groningen; d.r.veenstra@rug.nl")
pdf.bullet("Christian Berger, PhD, Pontificia Universidad Católica de Chile; cberger@uc.cl")
pdf.bullet("Ernesto Treviño, PhD, Professor of Education, Pontificia Universidad Católica de Chile; ernesto.trevino@uc.cl")

pdf.output(OUT)
print("Wrote", OUT)
