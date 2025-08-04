import streamlit as st
import requests
from urllib.parse import urljoin
from bs4 import BeautifulSoup

st.set_page_config(page_title="SEO Audit Tool", layout="centered")
st.title("🔍 SEO Audit Tool (Prototyp)")

# Domain-Eingabe
url = st.text_input("Gib eine Domain ein (inkl. https://)", "https://example.com")

if st.button("Audit starten"):
    st.info("Starte Analyse ...")
    
    results = {}

    # Check 1: Erreichbarkeit (HTTP-Status)
    try:
        response = requests.get(url, timeout=10)
        results["Erreichbarkeit"] = f"{response.status_code} OK" if response.status_code == 200 else f"{response.status_code} Fehler"
    except Exception as e:
        results["Erreichbarkeit"] = f"Fehler: {str(e)}"

    # Check 2: HTTPS aktiv?
    results["HTTPS aktiv"] = "✅ Ja" if url.startswith("https://") else "❌ Nein"

    # Check 3: robots.txt vorhanden?
    try:
        robots_url = urljoin(url, "/robots.txt")
        r = requests.get(robots_url, timeout=5)
        results["robots.txt vorhanden"] = "✅ Ja" if r.status_code == 200 else "❌ Nein"
    except:
        results["robots.txt vorhanden"] = "❌ Fehler beim Abruf"

    # Check 4: sitemap.xml vorhanden?
    try:
        sitemap_url = urljoin(url, "/sitemap.xml")
        r = requests.get(sitemap_url, timeout=5)
        results["sitemap.xml vorhanden"] = "✅ Ja" if r.status_code == 200 else "❌ Nein"
    except:
        results["sitemap.xml vorhanden"] = "❌ Fehler beim Abruf"

    # Check 5: Title-Tag vorhanden?
    try:
        soup = BeautifulSoup(response.text, "html.parser")
        title_tag = soup.title.string.strip() if soup.title else None
        results["<title>-Tag"] = f"✅ {title_tag}" if title_tag else "❌ Nicht vorhanden"
    except:
        results["<title>-Tag"] = "❌ Fehler beim Parsen"

    # Ergebnisse anzeigen
    st.subheader("Ergebnisse")
    for check, result in results.items():
        st.write(f"**{check}:** {result}")

    st.success("Audit abgeschlossen.")
