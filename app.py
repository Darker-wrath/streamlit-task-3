import random
import streamlit as st

st.set_page_config(page_title="Мой Streamlit-проект", page_icon="🎮", layout="wide")

# --- Уровень 3: инициализация состояния игры ---
if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.message = "Введи число от 1 до 100 и нажми «Проверить»."
    st.session_state.message_type = "info"

tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Главная",
    "🧠 Умный Инструмент",
    "🔗 Корисні посилання",
    "🎲 Вгадай число",
])

with tab1:
    st.title("Мой веб-додаток")
    st.write("Тут основна інформація про проєкт.")

with tab2:
    st.subheader("Умный Инструмент")
    st.write("Сюди можна додати свій інструмент або залишити як є.")

with tab3:
    st.subheader("🔗 Корисні посилання")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("- 🎮 [Streamlit Docs](https://docs.streamlit.io/)")
        st.markdown("- 🐍 [Python Tutorial](https://docs.python.org/3/tutorial/)")
    with col_b:
        st.markdown("- 💻 [GitHub](https://github.com/)")
        st.markdown("- 🧩 [MDN Web Docs](https://developer.mozilla.org/)")

with tab4:
    st.subheader("🎲 Гра: Вгадай число від 1 до 100")

    with st.container(border=True):
        left, right = st.columns([2, 1])

        with left:
            user_guess = st.number_input(
                "Твій варіант:",
                min_value=1,
                max_value=100,
                step=1,
                disabled=st.session_state.game_over,
            )

            btn_check, btn_reset = st.columns(2)
            with btn_check:
                if st.button("Перевірити", disabled=st.session_state.game_over, use_container_width=True):
                    st.session_state.attempts += 1
                    secret = st.session_state.secret_number

                    if user_guess < secret:
                        st.session_state.message = "📈 Загадане число БІЛЬШЕ!"
                        st.session_state.message_type = "info"
                    elif user_guess > secret:
                        st.session_state.message = "📉 Загадане число МЕНШЕ!"
                        st.session_state.message_type = "info"
                    else:
                        st.session_state.message = (
                            f"🎉 Перемога! Ти вгадав число {secret} за {st.session_state.attempts} спроб!"
                        )
                        st.session_state.message_type = "success"
                        st.session_state.game_over = True
                    st.rerun()

            with btn_reset:
                if st.button("Зіграти знову", use_container_width=True):
                    st.session_state.secret_number = random.randint(1, 100)
                    st.session_state.attempts = 0
                    st.session_state.game_over = False
                    st.session_state.message = "Нова гра почалась! Введи число від 1 до 100."
                    st.session_state.message_type = "info"
                    st.rerun()

        with right:
            st.metric("Спроб", st.session_state.attempts)
            st.caption("Діапазон: 1–100")

        if st.session_state.message_type == "success":
            st.success(st.session_state.message)
        else:
            st.info(st.session_state.message)