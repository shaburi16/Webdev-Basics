
function Card() {
  return (
    <div className="profile-card">

      <div className="card-banner">
        <span className="available">
          <span className="green-dot"></span>
          Available
        </span>

        <img
          src="https://i.pravatar.cc/400?img=47"
          alt="Profile"
          className="profile-img"
        />
      </div>

      <div className="card-content">
        <h1>Shaburi Chavan</h1>

        <h3>Frontend Developer</h3>

        <p>
          I love building beautiful and responsive
          web experiences using modern technologies.
        </p>

        <div className="social-links">
          <a href="https://github.com/shaburi16" target="_blank">GitHub</a>
          <a href="https://linkedin.com" target="_blank">LinkedIn</a>
          <a href="mailto:hello@example.com">Email</a>
        </div>

        <button className="connect-btn">
          Let's Connect ↗
        </button>
      </div>

    </div>
  )
}

export default Card
