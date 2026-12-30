import streamlit as st
import random
st.set_page_config(page_title="IFA Wisdom", page_icon="🕊️")
st.title("🕊️ IFA Wisdom")
st.write("Ẹ káàbọ̀. Ask your question, then cast Ifá for guidance.")
odu = []
odu.append(("Eji Ogbe", "Light, clarity and new beginnings. Your path is open."))
odu.append(("Oyeku Meji", "Patience and reflection. No rush, wisdom dey for silence."))
odu.append(("Iwori Meji", "Look inside yourself. The answer don already dey within."))
odu.append(("Odi Meji", "Protection and boundaries. Guard your energy."))
odu.append(("Irosun Meji", "Speak truth with calmness. Your words get power."))
odu.append(("Owonrin Meji", "Change dey come. Adapt, no fear."))
odu.append(("Obara Meji", "Humility and generosity go open doors for you."))
odu.append(("Okanran Meji", "Courage. Stand firm, but no fight unnecessary battle."))
odu.append(("Ogunda Meji", "Clear the road. Remove wetin dey block you."))
odu.append(("Osa Meji", "Spiritual protection. Pray and stay clean in heart."))
odu.append(("Ika Meji", "Careful planning. No make decision for anger."))
odu.append(("Oturupon Meji", "Healing and patience. Small small, e go better."))
odu.append(("Otura Meji", "Peace and blessing. Gratitude go multiply am."))
odu.append(("Irete Meji", "Perseverance. Your effort go bring result."))
odu.append(("Ose Meji", "Love, beauty and abundance dey near."))
odu.append(("Ofun Meji", "Deep wisdom. Listen to elders and your Ori."))
question = st.text_input("Wetin be your question?")
clicked = st.button("Cast Ifá 🐚")
name, meaning = random.choice(odu)
st.warning("First write your question.") if clicked and not question else None
st.success("Odù: " + name) if clicked and question else None
st.write(meaning) if clicked and question else None
st.info("Àṣẹ. Reflect on this message before you act.") if clicked and question else None                                                                st.info("Àṣẹ. Reflect on this message before you act.")