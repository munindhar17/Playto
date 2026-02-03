import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000/api";

function App() {
  const [token, setToken] = useState("");
  const [posts, setPosts] = useState([]);
  const [leaderboard, setLeaderboard] = useState([]);

  useEffect(() => {
    if (token) {
      fetchPosts();
      fetchLeaderboard();
    }
  }, [token]);

  const login = async () => {
    const res = await fetch(`${API}/login/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        username: "munindhar",   // your username
        password: "CentralLamp@786",
      }),
    });
    const data = await res.json();
    setToken(data.token);
  };

  const fetchPosts = async () => {
    const res = await fetch(`${API}/posts/`, {
      headers: { Authorization: `Token ${token}` },
    });
    setPosts(await res.json());
  };

  const likePost = async (id) => {
    await fetch(`${API}/posts/${id}/like/`, {
      method: "POST",
      headers: { Authorization: `Token ${token}` },
    });
    fetchPosts();
    fetchLeaderboard();
  };

  const fetchLeaderboard = async () => {
    const res = await fetch(`${API}/leaderboard/`, {
      headers: { Authorization: `Token ${token}` },
    });
    setLeaderboard(await res.json());
  };

  return (
    <div style={{ background: "#f5f7fb", minHeight: "100vh", padding: 30 }}>
      <div style={{ maxWidth: 900, margin: "0 auto" }}>
        
        <h1 style={{ textAlign: "center", marginBottom: 30 }}>
          🚀 Playto Community
        </h1>

        {!token && (
          <div style={{ textAlign: "center" }}>
            <button
              onClick={login}
              style={{
                padding: "12px 24px",
                fontSize: 16,
                background: "#4f46e5",
                color: "white",
                border: "none",
                borderRadius: 6,
                cursor: "pointer",
              }}
            >
              Login
            </button>
          </div>
        )}

        {token && (
          <>
            {/* Leaderboard */}
            <div
              style={{
                background: "white",
                padding: 20,
                borderRadius: 8,
                marginBottom: 30,
              }}
            >
              <h2>🏆 Leaderboard (Last 24h)</h2>
              <ul>
                {leaderboard.map((u) => (
                  <li key={u.user__id}>
                    <strong>{u.user__username}</strong> — {u.total_karma}
                  </li>
                ))}
              </ul>
            </div>

            {/* Posts */}
            <h2>📝 Posts</h2>

            {posts.map((p) => (
              <div
                key={p.id}
                style={{
                  background: "white",
                  padding: 20,
                  borderRadius: 8,
                  marginBottom: 20,
                }}
              >
                <div style={{ fontWeight: "bold", marginBottom: 5 }}>
                  {p.author.username}
                </div>

                <p style={{ marginBottom: 10 }}>{p.content}</p>

                <div
                  style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                  }}
                >
                  <span>❤️ {p.like_count}</span>

                  <button
                    onClick={() => likePost(p.id)}
                    style={{
                      padding: "6px 14px",
                      background: "#22c55e",
                      color: "white",
                      border: "none",
                      borderRadius: 4,
                      cursor: "pointer",
                    }}
                  >
                    Like
                  </button>
                </div>
              </div>
            ))}
          </>
        )}
      </div>
    </div>
  );
}

export default App;
