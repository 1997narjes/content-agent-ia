from groq import Groq
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ===== 1. GÉNÉRATEUR LINKEDIN =====

def generate_linkedin(topic: str, tone: str = "professionnel") -> str:
    print("💼 Génération post LinkedIn...")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"""Tu es un expert en marketing LinkedIn.
Génère un post LinkedIn {tone} sur: {topic}

Règles:
- Maximum 300 mots
- Commence par une phrase accrocheuse
- Utilise des emojis pertinents
- Termine par 3-5 hashtags populaires
- Inclus un appel à l'action
- Ton {tone}

Post LinkedIn:"""
        }]
    )
    return response.choices[0].message.content

# ===== 2. GÉNÉRATEUR TWITTER =====

def generate_twitter(topic: str) -> list:
    print("🐦 Génération thread Twitter...")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"""Tu es un expert Twitter/X.
Génère un thread de 5 tweets sur: {topic}

Règles:
- Chaque tweet maximum 280 caractères
- Numéroter: 1/5, 2/5, etc.
- Premier tweet accrocheur
- Dernier tweet avec call-to-action
- Hashtags dans le dernier tweet

Thread:"""
        }]
    )
    return response.choices[0].message.content

# ===== 3. GÉNÉRATEUR BLOG =====

def generate_blog(topic: str, keywords: list = []) -> str:
    print("📰 Génération article blog...")
    keywords_str = ", ".join(keywords) if keywords else "automatiquement"
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"""Tu es un expert en rédaction de contenu SEO.
Génère un article de blog complet sur: {topic}
Mots-clés SEO: {keywords_str}

Structure:
# Titre accrocheur
## Introduction (150 mots)
## Section 1 avec sous-titre
## Section 2 avec sous-titre
## Section 3 avec sous-titre
## Conclusion avec call-to-action

Règles:
- 600-800 mots total
- Optimisé SEO
- Informatif et engageant
- Français correct

Article:"""
        }]
    )
    return response.choices[0].message.content

# ===== 4. ADAPTATEUR DE CONTENU =====

def adapt_content(content: str, platform: str) -> str:
    print(f"🔄 Adaptation pour {platform}...")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{
            "role": "user",
            "content": f"""Adapte ce contenu pour {platform}.
Garde le même message mais adapte:
- Le ton et style
- La longueur
- Le format
- Les hashtags si nécessaire

Contenu original:
{content}

Contenu adapté pour {platform}:"""
        }]
    )
    return response.choices[0].message.content

# ===== 5. SAUVEGARDE =====

def save_content(content: str, platform: str, topic: str):
    folder = "contenu_genere"
    os.makedirs(folder, exist_ok=True)
    
    # Nettoyer le nom du fichier
    clean_topic = "".join(c for c in topic if c.isalnum() or c in (' ', '_')).strip()
    clean_topic = clean_topic.replace(' ', '_')[:20]
    
    filename = f"{folder}/{platform}_{clean_topic}_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# {platform.upper()} — {topic}\n\n")
        f.write(f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n")
        f.write(content)
    print(f"💾 Sauvegardé: {filename}")
    return filename 
# ===== 6. AGENT PRINCIPAL =====

def content_agent():
    print("=" * 50)
    print("✍️  Agent Générateur de Contenu IA")
    print("=" * 50)

    while True:
        print("\n📋 Que veux-tu générer ?")
        print("1. Post LinkedIn")
        print("2. Thread Twitter")
        print("3. Article Blog")
        print("4. Contenu pour toutes les plateformes")
        print("5. Quitter")

        choice = input("\nTon choix (1-5): ").strip()

        if choice == "5":
            print("Au revoir ! 👋")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("❌ Choix invalide !")
            continue

        topic = input("\n📌 Sujet du contenu: ").strip()
        if not topic:
            continue

        if choice == "1":
            print("\n🎨 Ton du post:")
            print("1. Professionnel  2. Inspirant  3. Éducatif  4. Humoristique")
            tone_choice = input("Ton choix (1-4): ").strip()
            tones = {"1": "professionnel", "2": "inspirant", "3": "éducatif", "4": "humoristique"}
            tone = tones.get(tone_choice, "professionnel")

            content = generate_linkedin(topic, tone)
            print(f"\n{'='*50}")
            print("💼 POST LINKEDIN:")
            print(f"{'='*50}")
            print(content)
            save_content(content, "linkedin", topic)

        elif choice == "2":
            content = generate_twitter(topic)
            print(f"\n{'='*50}")
            print("🐦 THREAD TWITTER:")
            print(f"{'='*50}")
            print(content)
            save_content(content, "twitter", topic)

        elif choice == "3":
            keywords_input = input("🔑 Mots-clés SEO (séparés par virgule): ").strip()
            keywords = [k.strip() for k in keywords_input.split(",")] if keywords_input else []

            content = generate_blog(topic, keywords)
            print(f"\n{'='*50}")
            print("📰 ARTICLE BLOG:")
            print(f"{'='*50}")
            print(content)
            save_content(content, "blog", topic)

        elif choice == "4":
            print("\n🚀 Génération pour toutes les plateformes...")

            linkedin = generate_linkedin(topic)
            twitter = generate_twitter(topic)
            blog = generate_blog(topic)

            save_content(linkedin, "linkedin", topic)
            save_content(twitter, "twitter", topic)
            save_content(blog, "blog", topic)

            print(f"\n{'='*50}")
            print("✅ Contenu généré pour toutes les plateformes !")
            print(f"{'='*50}")
            print("\n💼 LINKEDIN:")
            print(linkedin[:200] + "...")
            print("\n🐦 TWITTER:")
            print(twitter[:200] + "...")
            print("\n📰 BLOG:")
            print(blog[:200] + "...")

# ===== LANCEMENT =====
content_agent()