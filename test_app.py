import fitz
from app import extraer_texto_pdf


def crear_pdf_prueba(ruta, texto):
    doc = fitz.open()
    pagina = doc.new_page()
    pagina.insert_text((50, 50), texto)
    doc.save(ruta)
    doc.close()


def test_extraer_texto_pdf_simple(tmp_path):
    ruta_pdf = str(tmp_path / "test.pdf")
    crear_pdf_prueba(ruta_pdf, "Hola, este es un PDF de prueba")

    texto_extraido = extraer_texto_pdf(ruta_pdf)

    assert "Hola" in texto_extraido
    assert "prueba" in texto_extraido


def test_extraer_texto_pdf_multiples_paginas(tmp_path):
    ruta_pdf = str(tmp_path / "test_multi.pdf")
    doc = fitz.open()

    pagina1 = doc.new_page()
    pagina1.insert_text((50, 50), "Contenido pagina uno")

    pagina2 = doc.new_page()
    pagina2.insert_text((50, 50), "Contenido pagina dos")

    doc.save(ruta_pdf)
    doc.close()

    texto_extraido = extraer_texto_pdf(ruta_pdf)

    assert "pagina uno" in texto_extraido
    assert "pagina dos" in texto_extraido