import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [emojiSequence, setEmojiSequence] = useState("");
  const [nickname, setNickname] = useState("");
  const [preview, setPreview] = useState("");
  const [stories, setStories] = useState([]);
  const [loadingPreview, setLoadingPreview] = useState(false);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");

  // Load stories on mount
  useEffect(() => {
    fetchStories();
  }, []);

  async function fetchStories() {
    try {
      const res = await axios.get("/api/stories/");
      setStories(res.data);
    } catch (err) {
      console.error(err);
    }
  }

  async function handlePreview() {
    setError("");
    if (!emojiSequence.trim()) {
      setPreview("");
      return;
    }
    try {
      setLoadingPreview(true);
      const res = await axios.post("/api/translate-preview/", {
        emoji_sequence: emojiSequence,
        author_nickname: nickname || "Someone",
      });
      setPreview(res.data.translation);
    } catch (err) {
      setError("Could not get translation preview");
    } finally {
      setLoadingPreview(false);
    }
  }

  async function handleSave() {
    setError("");
    if (!emojiSequence.trim()) {
      setError("Please enter some emojis first");
      return;
    }
    try {
      setSaving(true);
      const res = await axios.post("/api/stories/", {
        emoji_sequence: emojiSequence,
        author_nickname: nickname || "Anonymous",
      });
      setEmojiSequence("");
      setPreview(res.data.translation);
      await fetchStories();
    } catch (err) {
      setError(
        err.response?.data?.error || "Could not save story"
      );
    } finally {
      setSaving(false);
    }
  }

  async function handleLike(id) {
    try {
      await axios.post(`/api/stories/${id}/like/`);
      await fetchStories();
    } catch (err) {
      console.error(err);
    }
  }

  // Trigger preview when emojis change with simple debounce
  useEffect(() => {
    const timeoutId = setTimeout(() => {
      handlePreview();
    }, 400);
    return () => clearTimeout(timeoutId);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [emojiSequence, nickname]);

  return (
    <div className="app-container">
      <h1>Emoji Story Generator</h1>

      <div className="composer-card">
        <div className="field">
          <label>Nickname</label>
          <input
            type="text"
            placeholder="Your nickname"
            value={nickname}
            onChange={(e) => setNickname(e.target.value)}
          />
        </div>

        <div className="field">
          <label>Emoji story</label>
          <textarea
            placeholder="Type your story using emojis only"
            value={emojiSequence}
            onChange={(e) => setEmojiSequence(e.target.value)}
          />
          <small>Example: 🏃🌧️🐱🐟</small>
        </div>

        {error && <div className="error">{error}</div>}

        <button onClick={handleSave} disabled={saving}>
          {saving ? "Saving..." : "Save story"}
        </button>

        <div className="preview">
          <h2>Live translation</h2>
          {loadingPreview ? (
            <p className="fade">Translating...</p>
          ) : (
            <p className={preview ? "fade" : ""}>
              {preview || "Your funny translation will appear here"}
            </p>
          )}
        </div>
      </div>

      <section className="stories-section">
        <h2>Popular stories</h2>
        {stories.length === 0 && <p>No stories yet. Be the first.</p>}
        <div className="stories-grid">
          {/* {stories
            .sort((a, b) => b.likes - a.likes)
            .map((story) => (
              <div key={story.id} className="story-card">
                <div className="emoji">{story.emoji_sequence}</div>
                <div className="translation">{story.translation}</div>
                <div className="meta">
                  <span>by {story.author_nickname}</span>
                  <button onClick={() => handleLike(story.id)}>
                    ❤️ {story.likes}
                  </button>
                </div>
              </div>
            ))} */}
        </div>
      </section>
    </div>
  );
}

export default App;
