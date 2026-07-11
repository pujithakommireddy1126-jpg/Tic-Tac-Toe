import streamlit as st

st.title("🎮 Tic-Tac-Toe")

# Initialize board
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
    st.session_state.player = "X"
    st.session_state.winner = None

board = st.session_state.board

# Check winner
def check_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in wins:
        if board[a] != "" and board[a] == board[b] == board[c]:
            return board[a]

    if "" not in board:
        return "Draw"

    return None

# Button click
def play(i):
    if board[i] == "" and st.session_state.winner is None:
        board[i] = st.session_state.player
        st.session_state.winner = check_winner()

        if st.session_state.winner is None:
            st.session_state.player = (
                "O" if st.session_state.player == "X" else "X"
            )

# Display board
for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        index = row * 3 + col
        cols[col].button(
            board[index] if board[index] else " ",
            key=index,
            on_click=play,
            args=(index,),
            use_container_width=True
        )

# Status
if st.session_state.winner == "Draw":
    st.info("🤝 It's a Draw!")
elif st.session_state.winner:
    st.success(f"🎉 Player {st.session_state.winner} Wins!")
else:
    st.write(f"**Current Player:** {st.session_state.player}")

# Restart
if st.button("🔄 Restart Game"):
    st.session_state.board = [""] * 9
    st.session_state.player = "X"
    st.session_state.winner = None
    st.rerun()