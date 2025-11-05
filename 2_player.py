import streamlit as st
import json
import os
import datetime
import io
import sys

def show_player_page():
    st.title("🎮 Player Participation Page")

    # --- Load challenge safely ---
    challenge = {}
    if os.path.exists("datachallenge.json"):
        try:
            with open("datachallenge.json", "r") as f:
                challenge = json.load(f)
        except json.JSONDecodeError:
            challenge = {}

    if not challenge:
        st.warning("⚠️ No challenge found! Admin needs to set one.")
        return

    # --- Competition not started yet ---
    if not challenge.get("started", False):
        st.info("The competition has not started yet.")
        if st.button("🚀 Start Challenge (Only first player can start)"):
            challenge['started'] = True
            challenge['start_time'] = datetime.datetime.now().isoformat()
            with open("datachallenge.json", "w") as f:
                json.dump(challenge, f, indent=4)
            # reset leaderboard
            with open("playerscores.json", "w") as f:
                json.dump([], f)
            st.success("✅ Competition started! Now other players can join.")
        return  # Stop execution until started

    # --- Competition started, show challenge ---
    st.subheader("📘 Current Challenge")
    st.write(f"**Question:** {challenge.get('question', '')}")
    st.write(f"**Example Input:** `{challenge.get('input', '')}`")
    st.write(f"**Expected Output:** `{challenge.get('expected', '')}`")

    # --- Player code submission ---
    st.divider()
    st.subheader("🧑‍💻 Submit Your Code")
    player_name = st.text_input("Enter your name:")
    code = st.text_area("Write your code here:")

    if st.button("Submit Code"):
        if player_name and code:
            # Capture player output
            old_stdout = sys.stdout
            redirected_output = sys.stdout = io.StringIO()
            try:
                exec(code, {})
                player_output = redirected_output.getvalue().strip()
            except Exception as e:
                st.error(f"❌ Error in code: {e}")
                sys.stdout = old_stdout
                return
            finally:
                sys.stdout = old_stdout

            # Compare with expected output
            expected_output = challenge.get('expected', '').strip()
            correct = player_output == expected_output

            # Load leaderboard safely
            scores = []
            if os.path.exists("playerscores.json"):
                try:
                    with open("playerscores.json", "r") as f:
                        scores = json.load(f)
                except (json.JSONDecodeError, FileNotFoundError):
                    scores = []

            # Add new submission
            scores.append({
                "name": player_name,
                "time": datetime.datetime.now().isoformat(),
                "correct": correct
            })

            # Save back
            with open("playerscores.json", "w") as f:
                json.dump(scores, f, indent=4)

            if correct:
                st.success(f"✅ Correct solution, {player_name}!")
            else:
                st.error(f"❌ Incorrect output, {player_name}. Try again.")
        else:
            st.error("⚠️ Please fill in your name and code before submitting.")

    # --- Show leaderboard ---
    st.divider()
    st.subheader("🏅 Leaderboard")

    scores = []
    if os.path.exists("playerscores.json"):
        try:
            with open("playerscores.json", "r") as f:
                scores = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            scores = []

    # Filter only correct submissions
    leaderboard = [s for s in scores if s.get("correct")]
    # Sort by submission time
    leaderboard.sort(key=lambda x: x.get("time", ""))

    if leaderboard:
        for i, player in enumerate(leaderboard, 1):
            st.write(f"{i}. {player['name']} - solved at {player['time']}")
    else:
        st.info("No correct submissions yet.")
