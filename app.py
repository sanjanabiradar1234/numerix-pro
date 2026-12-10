import streamlit as st
import math
import random

st.set_page_config(page_title="NUMERIX PRO | Number Theory Lab", page_icon="🔢", layout="wide")

# ---------- Styling ----------
st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #081326 0%, #101d3b 55%, #171334 100%); color: #f4f7ff;}
[data-testid="stSidebar"] {background: #0b1530;}
.hero {padding: 28px; border-radius: 20px; background: linear-gradient(110deg,#172e59,#35205d); border: 1px solid #4966a5;}
.hero h1 {font-size: 2.6rem; margin-bottom: 4px; color: white;}
.hero p {color: #dce7ff; font-size: 1.05rem;}
.panel {padding: 18px; border-radius: 15px; background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.13); margin-bottom: 12px;}
.small-note {color:#c6d4f2; font-size:.9rem;}
</style>
""", unsafe_allow_html=True)

def phi(n):
    if n < 1:
        return 0
    result, x = n, n
    p = 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            result -= result // p
        p += 1
    if x > 1:
        result -= result // x
    return result

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True

def fmt_steps_euler(a, n, exponent):
    ph = phi(n)
    return ph

def remainder_calculator():
    st.subheader("🧮 Modular Arithmetic Calculator")
    st.write("Calculate the remainder of a power: **aⁿ mod m**.")
    c1, c2, c3 = st.columns(3)
    with c1:
        a = st.number_input("Base (a)", min_value=0, max_value=1000000, value=3, step=1)
    with c2:
        exponent = st.number_input("Exponent (n)", min_value=0, max_value=1000000000, value=100, step=1)
    with c3:
        modulus = st.number_input("Modulus (m)", min_value=1, max_value=1000000, value=10, step=1)
    if st.button("Calculate remainder", type="primary"):
        result = pow(int(a), int(exponent), int(modulus))
        st.success(f"{a}^{exponent} mod {modulus} = **{result}**")
        st.info("Python calculates this efficiently without first creating the very large power.")

def euler_page():
    st.header("1. Euler's Theorem")
    st.markdown(r"""
    **Statement:** If gcd(a, n) = 1, then

    \[
    a^{\phi(n)} \equiv 1 \pmod n
    \]

    Here, φ(n) is Euler's totient function: the number of positive integers up to n that are relatively prime to n.
    """)
    st.markdown('<div class="panel"><b>Worked example</b><br>Find the remainder when 3¹⁰⁰ is divided by 10.<br>φ(10) = 4 and 3⁴ = 81 ≡ 1 (mod 10).<br>Therefore 3¹⁰⁰ = (3⁴)²⁵ ≡ 1 (mod 10).<br><b>Answer: 1</b></div>', unsafe_allow_html=True)
    st.subheader("Try Euler's theorem")
    a = st.number_input("Enter a", min_value=1, value=3, key="ea")
    n = st.number_input("Enter modulus n", min_value=2, value=10, key="en")
    k = st.number_input("Enter exponent", min_value=0, value=100, key="ek")
    if st.button("Solve using Euler", key="esolve"):
        if math.gcd(int(a), int(n)) != 1:
            st.error("Euler's theorem in this form requires gcd(a, n) = 1.")
        else:
            ph = phi(int(n))
            rem = pow(int(a), int(k), int(n))
            st.success(f"φ({n}) = {ph}")
            st.write(f"Since gcd({a}, {n}) = 1, Euler's theorem gives {a}^{ph} ≡ 1 (mod {n}).")
            st.write(f"Exact remainder: **{rem}**")
            st.caption(f"Exponent reduction: {k} = {ph} × {int(k)//ph} + {int(k)%ph}. The remainder is calculated modulo {n}.")

def wilson_page():
    st.header("2. Wilson's Theorem")
    st.markdown(r"""
    **Statement:** An integer p > 1 is prime if and only if

    \[
    (p-1)! \equiv -1 \pmod p
    \]

    In other words, the remainder of (p−1)! divided by a prime p is p−1.
    """)
    st.markdown('<div class="panel"><b>Worked example</b><br>Verify Wilson’s theorem for p = 7.<br>6! = 720 = 7 × 102 + 6.<br>Thus 6! ≡ 6 ≡ −1 (mod 7).<br><b>Wilson’s theorem is verified.</b></div>', unsafe_allow_html=True)
    p = st.number_input("Enter an integer p (2 to 20)", min_value=2, max_value=20, value=7, step=1, key="wp")
    if st.button("Check Wilson's theorem"):
        fact = math.factorial(int(p)-1)
        rem = fact % int(p)
        st.write(f"({p}−1)! = {fact}")
        st.write(f"Remainder after division by {p}: **{rem}**")
        if rem == int(p)-1:
            st.success(f"The remainder is {p}-1. Wilson's condition is satisfied; {p} is prime.")
        else:
            st.warning(f"The remainder is not {p}-1. Wilson's condition fails; {p} is composite.")

def fermat_page():
    st.header("3. Fermat's Little Theorem")
    st.markdown(r"""
    **Statement:** If p is prime and p does not divide a, then

    \[
    a^{p-1} \equiv 1 \pmod p
    \]

    This theorem is useful for simplifying large powers modulo a prime number.
    """)
    st.markdown('<div class="panel"><b>Worked example</b><br>Find the remainder when 2¹⁰⁰ is divided by 7.<br>Since 7 is prime, 2⁶ ≡ 1 (mod 7).<br>100 = 6 × 16 + 4.<br>Therefore 2¹⁰⁰ ≡ 2⁴ = 16 ≡ 2 (mod 7).<br><b>Answer: 2</b></div>', unsafe_allow_html=True)
    a = st.number_input("Enter a", min_value=0, value=2, key="fa")
    p = st.number_input("Enter prime modulus p", min_value=2, value=7, key="fp")
    k = st.number_input("Enter exponent", min_value=0, value=100, key="fk")
    if st.button("Solve using Fermat"):
        if not is_prime(int(p)):
            st.error("The modulus must be prime.")
        elif int(a) % int(p) == 0:
            st.error("This version of Fermat's theorem requires p not to divide a.")
        else:
            rem = pow(int(a), int(k), int(p))
            st.write(f"{a}^({p}-1) ≡ 1 (mod {p})")
            st.success(f"Remainder: **{rem}**")

def applications_page():
    st.header("🌍 Applications in Daily Life")
    st.write("These theorems are not usually used alone in everyday activities. They are part of number theory and modular arithmetic, which support important technologies.")
    apps = [
        ("Online banking and secure payments", "Cryptography uses prime numbers, modular arithmetic and related number-theory results to help protect digital transactions.", "When you pay a bill through a banking app, cryptographic protocols help protect information sent between your device and the bank.", "Euler's theorem is directly connected to the mathematics behind RSA; Fermat's theorem is useful in modular arithmetic and some cryptographic methods."),
        ("Secure websites and login systems", "Public-key cryptography helps establish secure communication and protect data.", "When a browser connects securely to a website, cryptographic operations help verify and protect the connection.", "Prime numbers and modular exponentiation are important building blocks. Password storage itself generally uses password-hashing algorithms, not these theorems directly."),
        ("Digital clocks and calendars", "Modular arithmetic models repeating cycles.", "If today is Monday, the day after 100 days is found using 100 mod 7 = 2, so it is Wednesday.", "This is an everyday illustration of modular arithmetic, not a direct use of Wilson's theorem."),
        ("Computer algorithms and data checking", "Remainder arithmetic appears in algorithms, cyclic counters and some error-detection methods.", "A program can use a remainder to keep a counter within 0 to 6 for the days of a week.", "Modular arithmetic is the shared idea; particular error-detection systems may use different mathematical methods.")
    ]
    for title, explanation, example, connection in apps:
        with st.expander(title, expanded=True):
            st.write(explanation)
            st.info("Example: " + example)
            st.caption("Connection: " + connection)
    st.warning("Accuracy note: Do not claim that Wilson's theorem directly runs bank payments or that every password system uses Fermat's theorem. The theorems provide mathematical foundations for selected number-theory and cryptographic methods.")

def practice_page():
    st.header("✍️ Practice Problems")
    questions = [
        ("Euler", "Find 2⁵⁰ mod 9.", "4", "Since 2⁶ ≡ 1 (mod 9), 2⁵⁰ ≡ 2² = 4 (mod 9)."),
        ("Euler", "Find 3⁴⁰ mod 7.", "4", "3⁶ ≡ 1 (mod 7), and 40 = 6×6 + 4. Thus 3⁴⁰ ≡ 3⁴ = 81 ≡ 4."),
        ("Fermat", "Find 3⁵⁰ mod 11.", "1", "3¹⁰ ≡ 1 (mod 11), and 50 = 10×5. The remainder is 1."),
        ("Fermat", "Find 5¹⁰⁰ mod 7.", "2", "5⁶ ≡ 1 (mod 7), and 100 = 6×16 + 4. 5⁴ = 625 ≡ 2 (mod 7)."),
        ("Wilson", "What is the remainder of 10! divided by 11?", "10", "Wilson's theorem gives 10! ≡ −1 ≡ 10 (mod 11), since 11 is prime.")
    ]
    for i, (topic, q, ans, solution) in enumerate(questions, 1):
        with st.expander(f"Problem {i} — {topic}"):
            st.write(q)
            if st.button("Show solution", key=f"sol{i}"):
                st.success(f"Answer: {ans}")
                st.write(solution)

def quiz_page():
    st.header("📝 Quick Quiz")
    quiz = [
        ("Which condition is required for Euler's theorem?", ["gcd(a,n)=1", "n must be prime", "a must be even", "n must be 1"], 0, "Euler's theorem requires a and n to be coprime."),
        ("For prime p, what is (p−1)! modulo p?", ["0", "1", "p−1", "p"], 2, "Wilson's theorem states (p−1)! ≡ −1 ≡ p−1 (mod p)."),
        ("Fermat's Little Theorem requires the modulus to be:", ["Composite", "Prime", "Even", "Zero"], 1, "The standard form requires a prime modulus p and p does not divide a."),
        ("If today is Monday, what day is it after 100 days?", ["Monday", "Tuesday", "Wednesday", "Thursday"], 2, "100 mod 7 = 2, so move forward two days.")
    ]
    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}
    for i, (q, opts, correct, explanation) in enumerate(quiz):
        st.markdown(f"**Q{i+1}. {q}**")
        selected = st.radio("Choose one:", opts, key=f"quiz_{i}", index=None)
        st.session_state.quiz_answers[i] = selected
    if st.button("Submit quiz", type="primary"):
        score = 0
        for i, (_, opts, correct, explanation) in enumerate(quiz):
            chosen = st.session_state.quiz_answers.get(i)
            if chosen == opts[correct]:
                score += 1
        percent = score / len(quiz) * 100
        st.success(f"Your score: {score}/{len(quiz)} — {percent:.0f}%")
        for i, (q, opts, correct, explanation) in enumerate(quiz):
            chosen = st.session_state.quiz_answers.get(i)
            if chosen == opts[correct]:
                st.write(f"Q{i+1}: Correct — {explanation}")
            else:
                st.write(f"Q{i+1}: Correct answer: {opts[correct]}. {explanation}")

def formulas_page():
    st.header("📘 Formula Sheet")
    st.markdown(r"""
    **Euler's Theorem**

    \[
    a^{\phi(n)} \equiv 1 \pmod n,\quad \gcd(a,n)=1
    \]

    **Euler's Totient Function**

    If \(n=p_1^{k_1}p_2^{k_2}\cdots p_r^{k_r}\), then

    \[
    \phi(n)=n\left(1-\frac1{p_1}\right)\left(1-\frac1{p_2}\right)\cdots\left(1-\frac1{p_r}\right)
    \]

    **Wilson's Theorem**

    \[
    (p-1)! \equiv -1 \pmod p \quad \text{if and only if }p\text{ is prime}
    \]

    **Fermat's Little Theorem**

    \[
    a^{p-1}\equiv1\pmod p,\quad p\text{ prime and }p\nmid a
    \]

    **Modular arithmetic**

    \[
    a\equiv b\pmod n \quad \text{means } n\mid(a-b)
    \]
    """)


def formulas_page():
    st.header("📘 Formula Sheet")
    st.write("Easy formulas, explanations and solved examples.")

    st.subheader("1. Euler's Theorem")
    st.latex(r"a^{\phi(n)} \equiv 1 \pmod n")
    st.info("Condition: a and n must be coprime (GCD = 1).")
    st.write("Meaning: The remainder is 1 when a is raised to the power phi(n) and divided by n.")
    st.write("Example: 2^6 = 64. When 64 is divided by 9, the remainder is 1.")
    st.latex(r"2^6 \equiv 1 \pmod 9")

    st.divider()
    st.subheader("2. Euler's Totient Function")
    st.latex(r"\phi(n)=n\prod_{p\mid n}\left(1-\frac{1}{p}\right)")
    st.write("Meaning: It counts the positive integers from 1 to n that are coprime to n.")
    st.write("Example: Find phi(10).")
    st.latex(r"\phi(10)=10\left(1-\frac12\right)\left(1-\frac15\right)=4")
    st.success("Answer: 4")

    st.divider()
    st.subheader("3. Wilson's Theorem")
    st.latex(r"(p-1)! \equiv -1 \pmod p")
    st.info("Condition: p must be a prime number.")
    st.write("Meaning: A number p greater than 1 is prime if and only if (p-1)! leaves remainder p-1 when divided by p.")
    st.write("Example: For p = 5, 4! = 24.")
    st.latex(r"24 \bmod 5=4")
    st.success("Answer: 5 is prime.")

    st.divider()
    st.subheader("4. Fermat's Little Theorem")
    st.latex(r"a^{p-1}\equiv 1\pmod p")
    st.info("Condition: p is prime and p does not divide a.")
    st.write("Meaning: It helps us calculate remainders of large powers.")
    st.write("Example: Find 3^6 mod 7.")
    st.latex(r"3^6=729,\quad 729\bmod 7=1")
    st.success("Answer: 1")

    st.divider()
    st.subheader("5. Modular Arithmetic")
    st.latex(r"a\equiv b\pmod n")
    st.write("Meaning: Both numbers leave the same remainder when divided by n.")
    st.write("Example: 17 and 7 both leave remainder 2 when divided by 5.")
    st.latex(r"17\equiv 7\pmod 5")
    st.success("Answer: Both remainders are 2.")

    st.divider()
    st.info("Tip: Always check the conditions before applying a theorem.")
    
# ---------- Navigation ----------
st.sidebar.title("🔢 NUMERIX PRO")
st.sidebar.caption("Number Theory Learning Lab")
page = st.sidebar.radio("Navigate", [
    "Home", "Euler's Theorem", "Wilson's Theorem",
    "Fermat's Little Theorem", "Daily-life Applications",
    "Practice Problems", "Interactive Calculator", "Formula Sheet", "Quiz"
])
st.sidebar.markdown("---")
st.sidebar.caption("VTU 2025 Scheme • Engineering Mathematics")

if page == "Home":
    st.markdown("""
    <div class="hero">
      <h1>NUMERIX PRO</h1>
      <p>Explore Euler's Theorem, Wilson's Theorem and Fermat's Little Theorem through formulas, examples, applications and interactive practice.</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    a, b, c = st.columns(3)
    a.metric("Core theorems", "03")
    b.metric("Learning sections", "09")
    c.metric("Practice quiz", "04 questions")
    st.subheader("Welcome to the Number Theory Lab")
    st.write("Learn how mathematical ideas about prime numbers, powers and remainders connect to computing and secure digital communication.")
    cols = st.columns(3)
    for col, name, desc in zip(cols, ["Euler's Theorem", "Wilson's Theorem", "Fermat's Little Theorem"],
                               ["Uses Euler's totient function.", "Provides a test for primality.", "Simplifies powers modulo a prime."]):
        with col:
            st.markdown(f'<div class="panel"><h3>{name}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
    st.info("Start with a theorem from the sidebar, then explore the applications and test your understanding with the quiz.")
elif page == "Euler's Theorem":
    euler_page()
elif page == "Wilson's Theorem":
    wilson_page()
elif page == "Fermat's Little Theorem":
    fermat_page()
elif page == "Daily-life Applications":
    applications_page()
elif page == "Practice Problems":
    practice_page()
elif page == "Interactive Calculator":
    remainder_calculator()
elif page == "Formula Sheet":
    formulas_page()
elif page == "Quiz":
    quiz_page()

st.markdown("---")
st.caption("NUMERIX PRO • Educational project • Built with Python and Streamlit")
