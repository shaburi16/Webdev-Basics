
function Card() {
  return (
    <div className="profile-card">

      <div className="card-top">
        <span className="tag">AVAILABLE FOR WORK</span>
        <span className="dot"></span>
      </div>

      <div className="profile-image">
        <img
          src="https://i.pravatar.cc/150?img=12"
          alt="Profile"
        />
      </div>

      <h2>Alex Morgan</h2>
      <p className="role">Frontend Developer</p>

      <p className="description">
        I build beautiful and interactive
        web experiences using modern technologies.
      </p>

      <div className="skills">
        <span>React</span>
        <span>JavaScript</span>
        <span>CSS</span>
      </div>

      <button className="contact-btn">
        Contact Me ↗
      </button>

    </div>
  )
}

export default Card
