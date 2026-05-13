import streamlit as st

st.set_page_config(page_title="Yancouba DJITTE", page_icon=":tada:", layout="wide")
st.title("Yancouba DJITTE")
st.write("Bienvenue sur mon portfolio!")
st.write("Découvrez mon parcours, mes competences et mes projets!")
         

st.markdown("---")

with st.sidebar:
    st.image("yd.jpg")
    st.title("Yancouba DJITTE")
    st.subheader("Technicien Superieur en Agronomie")



st.subheader("Profil")
st.write("Je suis technicien supérieur en agronomie, passionné par l’agriculture durable, l’innovation et les technologies appliquées au développement rural.")
st.write("J’ai acquis des compétences en nutrition et développement des plantes, analyse des sols, technologie de l'information, ainsi qu’en gestion de projets.")
    
st.markdown("---")

st.subheader("Parcours")
st.write("2025/2026 : Deuxième année en Sciences Agricoles et Agroalimentaires à l’École Supérieure Polytechnique de Diamniadio")
st.write("2024/2025 : Première année en Sciences Agricoles et Agroalimentaires à l’École Supérieure Polytechnique de Diamniadio")
st.write("2023/2024 : Obtention du baccalauréat en série S2 au lycée de Médina Wandifa")
    
st.markdown("---")

st.subheader("Compétences")   

st.write("Nutrition et développement des plantes")
st.write("Analyse des sols")
st.write("Phytosanitaire")
st.write("Cartographie et télédétection")
st.write("Analyse de données")
st.write("Développement d'applications")
st.write("Gestion de projets")
st.write("Analyse statistique et traitement de données)")
st.subheader("Outils et technologies maîtrisés")
    
st.write("Python(programmation et développement d’applications)")
st.write("Streamlit(création d’applications web interactives)")
st.write("Pandas(analyse et manipulation de données)")
st.write("Matplotlib(visualisation de données et graphiques)")
st.write("QGIS(cartographie et systèmes d’information géographique)")   
st.write("Suite bureautique (Word, Excel, PowerPoint)")
st.write("R (analyse statistique et traitement de données")
if st.button("voir mes projets"):
    st.header("Projets")
    
    st.subheader("Plateforme de commercialisation agricole")

    col1, col2 = st.columns([2, 1])

    with col1:
     st.write("Développement d’une plateforme de commercialisation agricole destinée aux cultivateurs de ma commune rurale afin de faciliter la vente de leurs produits après la récolte et de les connecter aux restaurants et aux entreprises agroalimentaires.")

    with col2:
     st.image(
        "ky.jpg", width=300,
        use_container_width=True,caption="plateforme en cours de developement",
    )

    st.markdown("---")


    st.subheader("Gestion de production agricole familiale")

    st.write("Pilotage de la production agricole de notre exploitation familiale pendant 3 ans avec une amélioration du rendement au cours des saisons agricoles.")

  
with st.sidebar:
      
  st.markdown("Contactez moi pour plus d'information ou pour toute collaboration ")
  st.write("Email:djitteyancouba8@gmail.com")
  st.write("Adresse:Dakar, Cité Comico")
  






