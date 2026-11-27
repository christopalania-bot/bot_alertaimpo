import os
import re
from playwright.sync_api import sync_playwright

URL_LOGIN = "https://e-menu.sunat.gob.pe/cl-ti-itmenu/MenuInternet.htm?pestana=*&agrupacion=*&exe=ad"
RUC = os.environ["SUNAT_RUC"]
USUARIO = os.environ["SUNAT_USER"]
CLAVE = os.environ["SUNAT_PASS"]
DUA_PRUEBA = "18023"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
        locale="es-PE",
        viewport={"width": 1366, "height": 900}
    )
    page = context.new_page()

    print("1. Abriendo login SOL...")
    page.goto(URL_LOGIN, timeout=45000, wait_until="networkidle")
    page.screenshot(path="paso1_login.png")

    # Rellenar RUC, Usuario y Contraseña
    page.fill("#txtRuc", RUC)
    page.fill("#txtUsuario", USUARIO)
    page.fill("#txtContrasena", CLAVE)
    page.click("#btnAceptar")

    page.wait_for_timeout(5000)
    page.screenshot(path="paso2_menu.png")
    print("2. Título tras login:", page.title())

    # Buscar "levante" en la barra superior del menú SOL
    buscador = page.locator("input[type='text']").first
    if buscador.is_visible():
        buscador.fill("levante")
        page.wait_for_timeout(1500)
        page.locator("text=Consulta de levante").first.click()
        page.wait_for_timeout(4000)

    page.screenshot(path="paso3_formulario.png")

    # Buscar el frame donde carga el formulario de CONSULTAS DE IMPORTACION POR NUMERO DE DUA
    target_frame = None
    for frame in page.frames:
        if "CONSULTAS DE IMPORTACION" in frame.content() or frame.locator("input").count() > 2:
            if "Aduana" in frame.content():
                target_frame = frame
                break

    if target_frame:
        print("3. Formulario encontrado dentro de iframe. Consultando DUA:", DUA_PRUEBA)
        # Seleccionar Aduana 262 y Régimen 10 si no vienen por defecto
        selects = target_frame.locator("select")
        if selects.count() >= 2:
            selects.nth(0).select_option(value="262")
            selects.nth(1).select_option(value="10")

        # Rellenar Número de DUA (el input debajo de "Número de DUA")
        target_frame.locator("input[placeholder*='declaración'], input[name*='dua'], input[type='text']").nth(1).fill(DUA_PRUEBA)
        target_frame.locator("button:has-text('Consultar'), input[value*='Consultar']").first.click()
        page.wait_for_timeout(4000)
        page.screenshot(path="paso4_resultado.png", full_page=True)

        texto_resultado = target_frame.inner_text("body")
        m_salida = re.search(r"salida del veh[ií]culo de carga\s*:?\s*(\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2}:\d{2})", texto_resultado, re.I)
        m_levante = re.search(r"FECHA LEVANTE\s*:?\s*(\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2}:\d{2})", texto_resultado, re.I)

        print("Fecha salida vehículo:", m_salida.group(1) if m_salida else "No encontrada")
        print("Fecha levante:", m_levante.group(1) if m_levante else "No encontrada")
    else:
        print("No se detectó el iframe del formulario. Revisa paso2_menu.png y paso3_formulario.png")

    browser.close()
