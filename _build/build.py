# Genera ../index.html. Uso: python _build/build.py index.html (desde la raíz del repo).
# La carpeta _build no se publica en GitHub Pages.
import html

T = "./Imagenes/tech/"
TECH = {
    "nx": ("NX.jpg", "NX"), "rhino": ("rhino.jpg", "Rhinoceros"), "excel": ("excel.jpg", "Excel"),
    "foran": ("foran.jpg", "Foran"), "python": ("python.jpg", "Python"), "squish": ("squish.jpg", "Squish"),
    "maxsurf": ("maxsurf.jpg", "Maxsurf"), "solid": ("solid2.jpg", "SolidWorks"),
    "openfoam": ("OpenFOAM.png", "OpenFOAM"), "ansys": ("ansys.png", "Ansys"),
    "openfast": ("OpenFAST.png", "OpenFAST"), "freecad": ("freecad.png", "FreeCAD"),
    "matlab": ("matlab.png", "Matlab"), "autocad": ("autocad.png", "AutoCAD"), "bv": ("bv.jpg", "Bureau Veritas"),
    "navcad": ("navcad.png", "NavCAD"), "propcad": ("propcad.png", "PropCAD"),
}
EXTRA = {"mars": "MARS 2000", "steel": "STEEL"}

LI = "https://www.linkedin.com/in/juanmanuelmunozgodin/"

UI = {
    "es": dict(nav=[("sobremi", "Sobre mí"), ("experiencia", "Experiencia"), ("portfolio", "Proyectos y publicaciones"), ("estudios", "Estudios")],
               role="Ingeniero CFD | Ingeniero Naval y Oceánico", tech="Tecnologías", more="Más info", all="Todos",
               personal="Proyectos", group="Grupales", pubs="Publicaciones", tag_p="Personal", tag_g="Grupal",
               cv="./pdf/CV_JuanManuel_MunozGodin.pdf", copy="Copiar email", copied="Copiado",
               top="Volver arriba"),
    "en": dict(nav=[("aboutme", "Professional Summary"), ("experience", "Experience"), ("projects", "Projects and publications"), ("education", "Education")],
               role="CFD Engineer | MSc Naval Architect and Marine Engineer", tech="Technologies", more="More info", all="All",
               personal="Projects", group="Group", pubs="Publications", tag_p="Personal", tag_g="Group",
               cv="./pdf/Munoz Godin Juan Manuel - English CV.pdf", copy="Copy email", copied="Copied",
               top="Back to top"),
}

ABOUT = {
    "es": ["Soy ingeniero CFD especializado en hidrodinámica naval. Desde inicios de 2025, en Vicus Desarrollos Tecnológicos, he participado en más de 20 proyectos con OpenFOAM: evaluación hidrodinámica de buques y diseño y optimización de formas, hélices y dispositivos de ahorro de energía (ESDs). Además, desarrollo herramientas con Python e IA para automatizar los flujos de simulación y postprocesado.",
           "Soy Ingeniero Naval y Oceánico por la Universidad Politécnica de Madrid. Mi base hidrodinámica empezó en el canal de ensayos del INTA-CEHIPAR, con modelos físicos. Esa experiencia me ayuda a interpretar y validar con criterio los resultados numéricos."],
    "en": ["I am a CFD engineer specialized in ship hydrodynamics. Since early 2025, at Vicus Desarrollos Tecnológicos, I have contributed to more than 20 projects using OpenFOAM: hydrodynamic assessment of ships, and design and optimization of hull forms, propellers and energy saving devices (ESDs). I also develop Python and AI tools to automate simulation and post-processing workflows.",
           "I hold an MSc in Naval Architecture and Marine Engineering from the Universidad Politécnica de Madrid. My hydrodynamic background began at the INTA-CEHIPAR towing tank, working with physical models. That experience helps me interpret and validate numerical results with sound judgement."],
}

SUB = {
    "es": dict(exp=("Experiencia", "Desarrollo profesional en el <strong>sector Naval</strong>"),
               proj=("Proyectos y publicaciones", ""),
               edu=("Estudios", "Educación y Certificaciones"), about="Sobre mí"),
    "en": dict(exp=("Experience", "Professional development in the <strong>Naval sector</strong>"),
               proj=("Projects and publications", ""),
               edu=("Education", "Education and Certifications"), about="Professional Summary"),
}

EXP = [
    dict(org="Vicus Desarrollos Tecnológicos", date={"es": "02/2025 - actualidad", "en": "02/2025 - present"}, link=LI,
         logo="vicus.png", role={"es": "Ingeniero CFD", "en": "CFD Engineer"},
         items={"es": ["Más de 20 proyectos de hidrodinámica naval, con desarrollo progresivamente autónomo.", "Evaluación hidrodinámica de buques con CFD (OpenFOAM).", "Diseño y optimización de formas de carena.", "Diseño y optimización de hélices y dispositivos de ahorro de energía (ESDs).", "Automatización de flujos de simulación y postprocesado con Python e IA."],
                "en": ["20+ ship hydrodynamics projects, progressively taking full ownership of their development.", "Hydrodynamic assessment of ships with CFD (OpenFOAM).", "Hull form design and optimization.", "Design and optimization of propellers and energy saving devices (ESDs).", "Automation of simulation and post-processing workflows with Python and AI."]},
         tech=["openfoam", "rhino", "navcad", "propcad", "python"]),
    dict(org="Navantia S.A", logo="navantia.png", date={"es": "10/2024 - 02/2025", "en": "10/2024 - 02/2025"}, link=LI,
         role={"es": 'Contrato para proyecto europeo "European Patrol Corvette" en departamento de arquitectura naval',
               "en": "Contract for European project “European Patrol Corvette” in naval architecture department"},
         items={"es": ["Realización de maqueta digital del proyecto.", "Diseño y comprobación de rutas de escape.", "Comprobación de protección pasiva a fuego."],
                "en": ["Creation of a digital model of the project.", "Design and testing of the evacuation routes.", "Checking of passive fire protection in the ship"]},
         tech=["nx", "rhino"]),
    dict(org="Siemens Digital Industries", logo="siemens.svg", date={"es": "02/2023 - 06/2024", "en": "02/2023 - 06/2024"}, link=LI,
         role={"es": "Becario en Quality Assurance and Quality control", "en": "Intern in Quality Assurance and Quality control"},
         items={"es": ["Validación y pruebas de nuevos desarrollos en NX para arquitectura naval, garantizando su correcta integración.",
                       "Ejecución de más de 50 pruebas automáticas en los módulos FSYSD, FDEFIN y FPIPE de Foran, utilizando Squish froglogic con Python."],
                "en": ["Validation and testing of new developments in NX for naval architecture, ensuring their proper integration.",
                       "Execution of over 50 automated tests in the FSYSD, FDEFIN, and FPIPE modules of Foran, using Squish Froglogic with Python."]},
         tech=["foran", "nx", "python"]),
    dict(org="INTA CEHIPAR", logo="inta.png", date={"es": "09/2022 - 02/2023", "en": "09/2022 - 02/2023"}, link=LI,
         role={"es": "Estudiante en prácticas en Canal de Aguas tranquilas", "en": "Intership student in Calm Water Basin"},
         items={"es": ["Seguimiento y extrapolación de resultados en ensayos hidrodinámicos, aplicados a modelos reales en más de 5 proyectos.",
                       "Apoyo en ensayos de cavitación y en el canal de olas, contribuyendo al estudio de nuevos software CAD/CAM."],
                "en": ["Monitoring and extrapolation of results in hydrodynamic tests applied to real models in more than 5 projects.",
                       "Assistance in cavitation tests and in the wave channel, contributing to the study of new CAD/CAM software."]},
         tech=["rhino", "maxsurf", "navcad"]),
]

P = "./Imagenes/proyects/"
PROJ = [
    dict(kind="p", img=P + "TFM_openfoam.jpg", pdf="./pdf/TFM-369_Juan_Manuel_Munoz_Godin.pdf", repo="https://github.com/jmmungod6/TFM-369-JuanManuel-Munoz",
         title={"es": "TFM. Plataforma semisumergible para aerogenerador offshore de 15 MW con acuicultura", "en": "Master's Thesis. Semi-submersible platform for a 15 MW offshore wind turbine with aquaculture"},
         items={"es": ["Diseño conceptual, fondeo, estabilidad y escantillonado de la plataforma", "Más de 68 simulaciones acopladas aero-hidro-servo-elásticas en OpenFAST", "Caracterización de masa añadida y amortiguamiento con CFD en OpenFOAM"],
                "en": ["Conceptual design, mooring, stability and structural scantlings of the platform", "68+ coupled aero-hydro-servo-elastic simulations in OpenFAST", "Added mass and damping characterization with CFD in OpenFOAM"]},
         tech=["openfoam", "openfast", "ansys", "maxsurf", "python"]),
    dict(kind="p", img=P + "openfoam_2.png", link="https://drive.google.com/file/d/1wGSanUQRxbEQofowe4bJewNjH2lrZ9aG/view?usp=sharing",
         title={"es": "Simulación CFD.", "en": "CFD Simulation."},
         items={"es": ["Obtención de resistencia al avance del buque mediante simulación CFD.", "Obtención del coeficiente de estela y comparación con fórmulas empíricas"],
                "en": ["Calculation of ship resistance using CFD simulation.", "Calculation of wake coefficient and comparison with empirical formulas."]},
         tech=["openfoam", "rhino", "excel"]),
    dict(kind="g", video="https://drive.google.com/file/d/1G0yVEI7b_MG4aDqQckB77-Qe4InbQdFk/preview",
         link="https://docs.google.com/presentation/d/1kYaPgyzkSrOQi1SCbDbCA7LVV72aknW5/edit?usp=sharing&ouid=117507221114035609541&rtpof=true&sd=true",
         title={"es": "Análisis numérico de una plataforma eólica flotante", "en": "Numerical analysis of a floating wind turbine platform"},
         items={"es": ["Simulación y comparación de resultados entre Ansys-Aqwa y OpenFAST", "Evaluación de los movimientos y tensiones de la plataforma; y parámetros de la turbina", "Por realizar la simulación en OpenFOAM"],
                "en": ["Simulation and comparison of results between Ansys-Aqwa and OpenFAST", "Evaluation of platform movements and stresses; and turbine parameters.", "For performing the simulation in OpenFOAM"]},
         tech=["ansys", "openfast", "openfoam", "rhino"]),
    dict(kind="g", img=P + "ansys.jpg", link="https://drive.google.com/file/d/124YH3jlM3bB8dncpDlsVLOH8s6LXdlyY/view?usp=sharing",
         title={"es": "Modelo numérico de una plataforma eólica flotante en condiciones operacionales y extremas", "en": "Numerical model of a floating wind platform under operational and extreme conditions"},
         items={"es": ["Modelado y simulación de la plataforma flotante a través de Ansys-Aqwa", "Evaluación de los movimientos y tensiones de la plataforma", "Análisis del sistema de anclaje"],
                "en": ["Modeling and simulation of the floating platform using ANSYS-AQWA.", "Evaluation of platform motions and stresses.", "Analysis of the mooring system."]},
         tech=["rhino", "maxsurf", "ansys"]),
    dict(kind="p", img=P + "FreeCAD.png", link=LI,
         title={"es": "TFG. Modelos de predicción de resistencia al avance en FreeCAD", "en": "Final Degree Project. Resistance prediction models in FreeCAD"},
         items={"es": ["Implementación de modelos semi-empíricos de predicción de resistencia al avance dentro del software libre FreeCAD", "Método de Holtrop y método de Amadeo"],
                "en": ["Implementation of semi-empirical models for resistance prediction in the open-source software FreeCAD.", "Holtrop method and Amadeo method."]},
         tech=["freecad", "maxsurf", "python", "excel"]),
    dict(kind="g", img=P + "helice2.png", link="https://drive.google.com/file/d/1beg_A5ZgtTfP78utcpz_a39oGhFgeGOF/view?usp=sharing",
         title={"es": "Diseño, optimización y fabricación de hélice", "en": "Propeller design, optimization, and manufacturing"},
         items={"es": ["Diseño de hélice para condiciones operacionales de buque modelo", "Comparación de softwares (jSDN y OpenPROP) y series sistemáticas para su optimización", "Fabriación de hélice de D = 200mm en 3D"],
                "en": ["Propeller design for model ship operational conditions.", "Comparison of software (jSDN and OpenPROP) and systematic series for optimization.", "3D printing of a propeller with D = 200mm."]},
         tech=["rhino", "matlab"]),
    dict(kind="g", img=P + "HAB.png", link="https://drive.google.com/file/d/1qZbMLzKN9Zs9www1E4c4yfA9c8esVU5x/view?usp=sharing",
         title={"es": "Análisis hidrodinámico y diseño de su propulsor de un buque histórico", "en": "Hydrodynamic analysis and propeller design of a historical ship"},
         items={"es": ["Cálculo de la resistencia al avance a través de métodos manuales, modelos semi-empíricos y CFD", "Diseño y comparación del propulsor por diversos métodos"],
                "en": ["Resistance calculation using manual methods, semi-empirical models, and CFD.", "Design and comparison of the propeller using various methods."]},
         tech=["rhino", "maxsurf", "matlab", "openfoam", "freecad"]),
    dict(kind="g", img=P + "Modificacion estructural.png", link="https://drive.google.com/file/d/1XCjVrAket6fKBrUjH4yRIYxZWlGeEGyu/view?usp=sharing",
         title={"es": "Modificación estructural", "en": "Structural modification"},
         items={"es": ["Transformación de un buque portacontenedores mediante un aumento de manga igual al largo de un contenedor", "Aumento de la carga de contenedores en un 13.1%", "Estudio de viabilidad estructural"],
                "en": ["Conversion of a container ship by increasing its beam to the length of a container.", "Increase in container load by 13.1%.", "Structural feasibility study."]},
         tech=["bv", "mars", "steel"]),
    dict(kind="g", video="https://drive.google.com/file/d/1IoCbuX5LOXet8JVTy0mfgPzo2tfftV_2/preview", link="https://drive.google.com/file/d/1sMilYOjuV0BlCVBuDFGQiPcc9bJfNdOg/view?usp=sharing",
         title={"es": "Análisis de maniobrabilidad y resistencia añadida en el buque", "en": "Maneuverability analysis and added resistance in the ship"},
         items={"es": ["Evaluación de la maniobrabilidad a través del cálculo de los coeficientes de maniobrarbilidad", "Estimación de la resistencia añadida en olas"],
                "en": ["Evaluation of maneuverability through the calculation of maneuverability coefficients.", "Estimation of added resistance in waves."]},
         tech=["maxsurf", "matlab", "excel"]),
    dict(kind="g", img=P + "plataforma.png", link="https://drive.google.com/file/d/1-al24wxMaADT03-CS7iv0SvZj2vvkqzZ/view?usp=sharing",
         title={"es": "Modelado y estudio de una plataforma TLP para la acuicultura de Salmón en el Atlántico Norte", "en": "Modeling and study of a TLP platform for salmon aquaculture in the North Atlantic"},
         items={"es": ["Análisis de las cargas aplicadas", "Modelado de la geometría en steel", "Evaluación de las tensiones y escantillonado de la plataforma"],
                "en": ["Analysis of applied loads.", "Modeling of the geometry in steel.", "Evaluation of stresses and scantling of the platform."]},
         tech=["bv", "mars", "steel"]),
]

PUBS = [
    dict(kind={"es": "Cotutorización de TFG", "en": "Bachelor's thesis co-supervision"}, pdf=None,
         title={"es": "Implementación del método semi-empírico de predicción de resistencia al avance de Savitsky para embarcaciones rápidas en el software libre FreeCAD.",
                "en": "Implementation of Savitsky's semi-empirical resistance prediction method for high-speed craft in the open-source software FreeCAD."},
         ref="GAN - 391"),
]
# Paper: va primero. Cambiar pdf por la URL del post de LinkedIn cuando esté publicado.
PUBS.insert(0, dict(kind={"es": "Artículo en congreso", "en": "Conference paper"},
         pdf="./pdf/ISSW2026_wind_heeling_moment_RANS_CFD.pdf",
         title={"es": "Wind heeling moment evaluation using RANS CFD: implications for the IMO Weather Criterion across five vessel types",
                "en": "Wind heeling moment evaluation using RANS CFD: implications for the IMO Weather Criterion across five vessel types"},
         ref="21st International Ship Stability Workshop (ISSW 2026) · Ferrol, Spain"))

EDU = [
    dict(title={"es": "Máster Habilitante Ingeniería Naval y Oceánica", "en": "Master's Degree in Naval and Oceanic Engineering"},
         org={"es": "Universidad Politécnica de Madrid", "en": "Universidad Politécnica de Madrid"},
         date={"es": "09/2023 - 02/2026", "en": "09/2023 - 02/2026"}, link=LI,
         tech=["openfoam", "openfast", "python", "ansys", "maxsurf"]),
    dict(title={"es": "Arquitectura Naval", "en": "Bachelor's Degree in Naval Architect"},
         org={"es": "Universidad Politécnica de Madrid", "en": "Universidad Politécnica de Madrid"},
         date={"es": "09/2019 - 06/2023", "en": "09/2019 - 06/2023"}, link=LI,
         tech=["rhino", "maxsurf", "autocad", "foran", "matlab"]),
]

e = html.escape
ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M6 4h6v6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


def chips(keys):
    out = []
    for k in keys:
        if k in TECH:
            f, n = TECH[k]
            out.append(f'<li class="chip"><img src="{T}{f}" alt="" loading="lazy" width="20" height="20">{n}</li>')
        else:
            out.append(f'<li class="chip chip--text">{EXTRA[k]}</li>')
    return '<ul class="chips">' + "".join(out) + "</ul>"


def ul(items):
    return '<ul class="bullets">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def more(link, lang):
    return f'<a class="more" href="{e(link)}" target="_blank" rel="noopener">{UI[lang]["more"]} {ARROW}</a>'


def head(num, title, sub):
    s = f'<p class="sec-sub">{sub}</p>' if sub else ""
    return f'<header class="sec-head"><h2>{title}</h2>{s}</header>'


def block(lang):
    u, s = UI[lang], SUB[lang]
    ids = [i for i, _ in u["nav"]]
    o = [f'<div class="lang-block" data-lang="{lang}" lang="{lang}">']
    # hero
    o.append(f'''<section class="hero" id="top-{lang}">
  <div class="hero-inner">
    <div class="hero-photo"><img src="./Imagenes/portada.jpg" alt="Juan Manuel Muñoz Godin" width="220" height="220"></div>
    <div class="hero-text">
      <h1>Juan Manuel Muñoz Godin</h1>
      <p class="hero-role">{u["role"]}</p>
      <div class="hero-actions">
        <a class="btn btn--primary" href="{e(u["cv"])}" download="Juan_Manuel_Munoz-CV.pdf"><i class="fa-solid fa-file-arrow-down"></i> CV</a>
        <a class="btn" href="{LI}" target="_blank" rel="noopener"><i class="fa-brands fa-linkedin-in"></i> LinkedIn</a>
        <button class="btn btn--ghost copy-mail" type="button" data-copied="{u["copied"]}" title="{u["copy"]}"><i class="fa-solid fa-envelope"></i> <span>juanma.munozgodin@gmail.com</span></button>
      </div>
    </div>
  </div>
</section>''')
    # about
    o.append(f'<section class="section" id="{ids[0]}">{head("01", s["about"], "")}<div class="about">' +
             "".join(f"<p>{e(p)}</p>" for p in ABOUT[lang]) + "</div></section>")
    # experience
    o.append(f'<section class="section" id="{ids[1]}">{head("02", *s["exp"])}<ol class="timeline">')
    for x in EXP:
        o.append(f'''<li class="tl-item"><span class="tl-node"></span><article class="card">
<div class="org"><img class="org-logo" src="./Imagenes/empresas/{x["logo"]}" alt="" width="48" height="48"><div><h3>{e(x["org"])}</h3><time>{x["date"][lang]}</time></div></div>
{f'<p class="card-role">{e(x["role"][lang])}</p>' if x["role"] else ""}{ul(x["items"][lang]) if x["items"] else ""}
<div class="card-foot"><div><p class="label">{u["tech"]}</p>{chips(x["tech"])}</div>{more(x["link"], lang)}</div></article></li>''')
    o.append("</ol></section>")
    # projects + publications (los grupales quedan guardados en un <template>, sin mostrarse)
    def plinks(x):
        if not x.get("pdf"):
            return more(x["link"], lang)
        h = f'<a class="more" href="{e(x["pdf"])}" target="_blank" rel="noopener">{"Ver PDF" if lang=="es" else "View PDF"} {ARROW}</a>'
        if x.get("repo"):
            h += f'<a class="more" href="{e(x["repo"])}" target="_blank" rel="noopener">{"Repositorio" if lang=="es" else "Repository"} {ARROW}</a>'
        return f'<div class="proj-links">{h}</div>'
    def pcard(x):
        if "video" in x:
            media = f'<iframe src="{x["video"]}" loading="lazy" allow="autoplay; fullscreen" title="{e(x["title"][lang])}"></iframe>'
        else:
            media = f'<img src="{e(x["img"])}" alt="{e(x["title"][lang])}" loading="lazy">'
        return f'''<article class="card project"><figure class="media">{media}</figure>
<div class="project-body"><h3>{e(x["title"][lang])}</h3>{ul(x["items"][lang])}
<div class="card-foot"><div><p class="label">{u["tech"]}</p>{chips(x["tech"])}</div>{plinks(x)}</div></div></article>'''
    o.append(f'<section class="section" id="{ids[2]}">{head("03", *s["proj"])}<h3 class="subhead">{u["personal"]}</h3><div class="grid">')
    o += [pcard(x) for x in PROJ if x["kind"] == "p"]
    o.append(f'</div><h3 class="subhead">{u["pubs"]}</h3><ul class="pubs">')
    for x in PUBS:
        link = f'<a class="more" href="{e(x["pdf"])}" target="_blank" rel="noopener">{"Ver PDF" if lang=="es" else "View PDF"} {ARROW}</a>' if x["pdf"] else ""
        if x.get("repo"):
            link += f'<a class="more" href="{e(x["repo"])}" target="_blank" rel="noopener">{"Repositorio" if lang=="es" else "Repository"} {ARROW}</a>'
        if link:
            link = f'<div class="pub-links">{link}</div>'
        o.append(f'<li class="card pub"><div><p class="pub-kind">{e(x["kind"][lang])}</p><p class="pub-title">{e(x["title"][lang])}</p><p class="pub-ref">{e(x["ref"])}</p></div>{link}</li>')
    o.append('</ul><template class="recamara">')
    o += [pcard(x) for x in PROJ if x["kind"] == "g"]
    o.append("</template></section>")
    # education
    o.append(f'<section class="section" id="{ids[3]}">{head("04", *s["edu"])}<div class="edu">')
    for x in EDU:
        o.append(f'''<article class="card"><div class="org"><img class="org-logo" src="./Imagenes/empresas/upm.png" alt="" width="48" height="48"><div><h3>{e(x["title"][lang])}</h3><time>{x["date"][lang]}</time></div></div>
<p class="card-role edu-org">{e(x["org"][lang])}</p><div class="card-foot"><div><p class="label">{u["tech"]}</p>{chips(x["tech"])}</div>{more(x["link"], lang)}</div></article>''')
    o.append("</div></section></div>")
    return "\n".join(o)


def nav(lang):
    u = UI[lang]
    return f'<ul class="nav-links" data-lang="{lang}">' + "".join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in u["nav"]) + "</ul>"


page = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Juan Manuel Muñoz Godin · Arquitecto Naval</title>
<meta name="description" content="Portfolio de Juan Manuel Muñoz Godin, Ingeniero Naval especializado en CFD e hidrodinámica.">
<meta name="theme-color" content="#003153">
<meta property="og:title" content="Juan Manuel Muñoz Godin · Naval Architect">
<meta property="og:image" content="./Imagenes/proyects/openfoam_2.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23003153'/%3E%3Cpath d='M5 19c4-5 7-5 11 0s7 5 11 0' fill='none' stroke='%23ffc900' stroke-width='2.5'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<script src="https://kit.fontawesome.com/d3f74db245.js" crossorigin="anonymous" defer></script>
<link rel="stylesheet" href="./css/estilos.css?v=4">
<script src="./JS/script.js?v=4" defer></script>
</head>
<body>
<header class="topbar">
  <a class="brand" href="#" aria-label="Inicio"><i class="fa-solid fa-anchor"></i><span>JMMG</span></a>
  <nav>{nav("es")}{nav("en")}</nav>
  <div class="lang-switch" role="group" aria-label="Idioma / Language"><button type="button" data-set-lang="es">ES</button><button type="button" data-set-lang="en">EN</button></div>
</header>
<main>
{block("es")}
{block("en")}
</main>
<footer class="footer">
  <p><span data-lang="es">Juan Manuel Muñoz · Ingeniero CFD</span><span data-lang="en">Juan Manuel Muñoz · CFD Engineer</span></p>
  <a href="#" class="to-top"><i class="fa-solid fa-anchor"></i></a>
</footer>
</body>
</html>
'''

import sys
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(page)
