import streamlit as st

st.set_page_config(page_title="Budget & Netto-Rechner", page_icon="💶", layout="centered")
st.title("💶 Budget & Netto-Rechner")

# --- REALISTISCHE BERECHNUNG DEUTSCHLAND 2026 ---
def berechne_abgaben_2026(brutto_jahr: float, kirchensteuer: bool = False, kinderlos: bool = True):
    if brutto_jahr <= 0:
        return 0.0, 0.0, 0.0

    bbg_kv_pv = 69750.0
    bbg_rv_av = 101400.0

    basis_kv_pv = min(brutto_jahr, bbg_kv_pv)
    basis_rv_av = min(brutto_jahr, bbg_rv_av)

    rv_an = basis_rv_av * 0.093
    av_an = basis_rv_av * 0.013
    kv_an = basis_kv_pv * (0.073 + 0.0145)
    pv_an = basis_kv_pv * (0.018 + (0.006 if kinderlos else 0.0))

    sozialabgaben = rv_an + av_an + kv_an + pv_an

    vorsorgeaufwand = rv_an + (basis_kv_pv * 0.070) + pv_an
    zve = max(0.0, brutto_jahr - 1230.0 - 36.0 - vorsorgeaufwand)

    x = int(zve)
    if x <= 12348:
        est = 0.0
    elif x <= 17799:
        y = (x - 12348.0) / 10000.0
        est = (914.51 * y + 1400.0) * y
    elif x <= 69878:
        z = (x - 17799.0) / 10000.0
        est = (173.10 * z + 2397.0) * z + 1034.87
    elif x <= 277825:
        est = 0.42 * x - 11135.63
    else:
        est = 0.45 * x - 19470.38

    est = float(int(est))
    soli = 0.0 if est <= 20350.0 else min(est * 0.055, (est - 20350.0) * 0.119)
    kist = est * 0.09 if kirchensteuer else 0.0
    steuern_gesamt = est + soli + kist

    return round(steuern_gesamt, 2), round(sozialabgaben, 2), round(brutto_jahr - steuern_gesamt - sozialabgaben, 2)


FAKTOREN = {"Woche": 52, "Monat": 12, "Jahr": 1}
ZEITRAEUME = ["Woche", "Monat", "Jahr"]

# Startwerte im Session-State anlegen
if "einnahmen" not in st.session_state:
    st.session_state.einnahmen = [
        {"name": "Gehalt (Brutto)", "betrag": 3500.0, "zeitraum": "Monat", "steuerpflichtig": True},
    ]

if "ausgaben" not in st.session_state:
    st.session_state.ausgaben = [
        {"name": "Wohnkosten", "betrag": 950.0, "zeitraum": "Monat"},
        {"name": "Abos", "betrag": 65.0, "zeitraum": "Monat"},
        {"name": "Essen", "betrag": 90.0, "zeitraum": "Woche"},
        {"name": "Mobilität", "betrag": 1200.0, "zeitraum": "Jahr"},
    ]

# --- 1. EINNAHMEN ---
st.subheader("1. Einnahmen")
for i, item in enumerate(st.session_state.einnahmen):
    c1, c2, c3, c4 = st.columns([3, 2, 2, 1])
    item["name"] = c1.text_input("Name", value=item["name"], key=f"ein_name_{i}", label_visibility="collapsed")
    item["betrag"] = c2.number_input("€", min_value=0.0, value=float(item["betrag"]), step=50.0, key=f"ein_bet_{i}", label_visibility="collapsed")
    item["zeitraum"] = c3.selectbox("Zeit", ZEITRAEUME, index=ZEITRAEUME.index(item["zeitraum"]), key=f"ein_zeit_{i}", label_visibility="collapsed")
    if c4.button("🗑️", key=f"ein_del_{i}") and len(st.session_state.einnahmen) > 1:
        st.session_state.einnahmen.pop(i)
        st.rerun()

if st.button("+ Einnahme hinzufügen"):
    st.session_state.einnahmen.append({"name": "Nebeneinkommen", "betrag": 0.0, "zeitraum": "Monat", "steuerpflichtig": True})
    st.rerun()

col_opt1, col_opt2 = st.columns(2)
kirchensteuer = col_opt1.checkbox("Kirchensteuer (9 %)", value=False)
kinderlos = col_opt2.checkbox("Kinderlos & >23 J. (+0,6 % PV)", value=True)

st.divider()

# --- 2. KOSTENPUNKTE ---
st.subheader("2. Kostenpunkte")
for i, item in enumerate(st.session_state.ausgaben):
    c1, c2, c3, c4 = st.columns([3, 2, 2, 1])
    item["name"] = c1.text_input("Kostenpunkt", value=item["name"], key=f"aus_name_{i}", label_visibility="collapsed")
    item["betrag"] = c2.number_input("€", min_value=0.0, value=float(item["betrag"]), step=10.0, key=f"aus_bet_{i}", label_visibility="collapsed")
    item["zeitraum"] = c3.selectbox("Zeit", ZEITRAEUME, index=ZEITRAEUME.index(item["zeitraum"]), key=f"aus_zeit_{i}", label_visibility="collapsed")
    if c4.button("🗑️", key=f"aus_del_{i}") and len(st.session_state.ausgaben) > 1:
        st.session_state.ausgaben.pop(i)
        st.rerun()

if st.button("+ Kostenpunkt hinzufügen"):
    st.session_state.ausgaben.append({"name": "Neuer Posten", "betrag": 0.0, "zeitraum": "Monat"})
    st.rerun()

# --- 3. BERECHNUNG ---
brutto_jahr = sum(item["betrag"] * FAKTOREN[item["zeitraum"]] for item in st.session_state.einnahmen)
steuern_jahr, sozialabgaben_jahr, netto_jahr = berechne_abgaben_2026(brutto_jahr, kirchensteuer, kinderlos)

ausgaben_jahr = sum(item["betrag"] * FAKTOREN[item["zeitraum"]] for item in st.session_state.ausgaben)
ersparnis_jahr = netto_jahr - ausgaben_jahr

st.divider()

# --- 4. AUSWERTUNG ---
st.subheader("3. Auswertung")
ansicht = st.radio("Anzeige pro:", ["Monat", "Jahr"], horizontal=True)
teiler = 12.0 if ansicht == "Monat" else 1.0

m1, m2, m3 = st.columns(3)
m1.metric(f"Brutto ({ansicht})", f"{brutto_jahr / teiler:,.2f} €")
m2.metric(f"Netto ({ansicht})", f"{netto_jahr / teiler:,.2f} €")
m3.metric(
    f"Ersparnis ({ansicht})",
    f"{ersparnis_jahr / teiler:,.2f} €",
    delta=f"{(ersparnis_jahr / netto_jahr * 100):.1f} % vom Netto" if netto_jahr > 0 else None,
)

if brutto_jahr > 0:
    st.markdown("#### Aufteilung vom Brutto")
    alle_posten = [
        ("Einkommensteuer + Soli", steuern_jahr),
        ("Sozialabgaben (KV/RV/AV/PV)", sozialabgaben_jahr),
    ] + [(item["name"], item["betrag"] * FAKTOREN[item["zeitraum"]]) for item in st.session_state.ausgaben]

    for name, jahreswert in alle_posten:
        prozent = (jahreswert / brutto_jahr) * 100
        balken = "🟩" * max(0, int(round(prozent / 3)))
        st.write(f"**{name}:** {jahreswert / teiler:,.2f} € ({prozent:.1f} %)  \n{balken}")
else:
    st.warning("Bitte gib oben ein Brutto-Gehalt über 0 € ein.")
