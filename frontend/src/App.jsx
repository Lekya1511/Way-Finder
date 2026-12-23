
import React, { useEffect, useRef, useState } from "react";
import L from "leaflet";
import { api } from "./api.js";
import "./app.css";

// ==================================================
// CONFIGURATION
// ==================================================

const USD_TO_INR = 92.8812;

const INTERESTS = [
  "heritage",
  "culture",
  "food",
  "nature",
  "adventure",
  "beaches",
  "shopping",
  "spirituality",
  "nightlife"
];

// Display USD and INR together.
const money = n => {
  const usd = Number(n) || 0;
  const inr = usd * USD_TO_INR;

  return `$${Math.round(usd).toLocaleString("en-US")} (₹${Math.round(
    inr
  ).toLocaleString("en-IN")})`;
};

const FALLBACK_IMAGE =
  "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=1200&q=85";

const DESTINATION_IMAGE_QUERIES = {
  Jaipur: "Hawa Mahal Jaipur India",
  Kyoto: "Kyoto Japan temples traditional streets",
  Lisbon: "Lisbon Portugal city architecture",
  "Ubud, Bali": "Ubud Bali Indonesia rice terraces",
  Hyderabad: "Charminar Hyderabad India",
  Goa: "Goa India beaches coastline",
  Munnar: "Munnar Kerala tea plantations",
  Manali: "Manali Himachal Pradesh mountains",
  "Leh Ladakh": "Pangong Lake Ladakh India",
  Varanasi: "Varanasi Ganges ghats India",
  Agra: "Taj Mahal Agra India",
  Rishikesh: "Rishikesh India Ganga river",
  Hampi: "Hampi Karnataka stone temples",
  Ooty: "Ooty Nilgiri hills India",
  Tokyo: "Tokyo Japan skyline",
  Bangkok: "Bangkok Thailand temples",
  Singapore: "Singapore Marina Bay skyline",
  Hanoi: "Hanoi Vietnam old quarter",
  Kathmandu: "Kathmandu Nepal Durbar Square",
  "Siem Reap": "Angkor Wat Cambodia",
  Dubai: "Burj Khalifa Dubai",
  Paris: "Eiffel Tower Paris France",
  Rome: "Colosseum Rome Italy",
  Barcelona: "Sagrada Familia Barcelona",
  Amsterdam: "Amsterdam Netherlands canals",
  Prague: "Prague Czech Republic old town",
  Interlaken: "Interlaken Switzerland Alps",
  "New York": "New York Manhattan skyline",
  Vancouver: "Vancouver Canada skyline mountains",
  "Rio de Janeiro": "Rio de Janeiro Christ the Redeemer",
  "Cape Town": "Table Mountain Cape Town South Africa",
  Istanbul: "Hagia Sophia Istanbul Turkey"
};

// ==================================================
// COMMON COMPONENTS
// ==================================================

const Err = ({ m }) =>
  m ? <div className="err" role="alert">{m}</div> : null;

const Load = () => (
  <div className="load">Preparing your journey...</div>
);

// ==================================================
// IMAGE COMPONENT WITH FALLBACK
// ==================================================

function TravelImage({
  src,
  alt,
  className = "",
  loading = "lazy"
}) {
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    setFailed(false);
  }, [src]);

  if (!src || failed) {
    return (
      <div
        className={`photo-fallback ${className}`}
        role="img"
        aria-label={alt}
      >
        <span>✈</span>
        <p>{alt}</p>
      </div>
    );
  }

  return (
    <img
      className={className}
      src={src}
      alt={alt}
      loading={loading}
      onError={() => setFailed(true)}
    />
  );
}

// ==================================================
// MAIN APP
// ==================================================

export default function App() {
  const [page, setPage] = useState("home");

  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(sessionStorage.getItem("user") || "null");
    } catch {
      return null;
    }
  });

  const [prefs, setPrefs] = useState(null);
  const [recs, setRecs] = useState([]);
  const [trip, setTrip] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const run = async fn => {
    setBusy(true);
    setError("");

    try {
      return await fn();
    } catch (e) {
      setError(e.message || "Something went wrong.");
      return null;
    } finally {
      setBusy(false);
    }
  };

  const login = u => {
    setUser(u);
    sessionStorage.setItem("user", JSON.stringify(u));
    setPage("prefs");
  };

  const logout = () => {
    setUser(null);
    sessionStorage.removeItem("user");
    setPage("home");
  };

  const go = p => {
    setError("");
    setPage(p);
    window.scrollTo({
      top: 0,
      behavior: "smooth"
    });
  };

  const needTrip = () =>
    !trip && (
      <div className="empty-state">
        <h2>Your journey starts here</h2>
        <p>You haven't created a trip yet.</p>

        <button
          className="cta"
          onClick={() => go("prefs")}
        >
          Plan a trip →
        </button>
      </div>
    );

  const nav = [
    ["prefs", "Plan"],
    ["recs", "Destinations"],
    ["itin", "Itinerary"],
    ["route", "Route"],
    ["budget", "Budget"],
    ["profile", "My trips"]
  ];

  return (
    <div className="app-shell">

      <nav className="navbar">

        <div
          className="brand"
          onClick={() => go("home")}
        >
          <span className="brand-icon">✈</span>

          <span className="brand-text">
            Wayfinder
            <small>AI travel planner</small>
          </span>
        </div>

        <div className="nav-links">
          {nav.map(([k, label]) => (
            <button
              key={k}
              className={page === k ? "on" : ""}
              onClick={() => go(k)}
            >
              {label}
            </button>
          ))}
        </div>

        {user ? (
          <button
            className="login-btn"
            onClick={logout}
          >
            Log out
          </button>
        ) : (
          <button
            className="login-btn"
            onClick={() => go("auth")}
          >
            ♙ Log in
          </button>
        )}

      </nav>

      <main className="main-content">

        <Err m={error} />

        {busy && <Load />}

        {page === "home" && (
          <Home go={go} user={user} />
        )}

        {page === "auth" && (
          <Auth run={run} onLogin={login} />
        )}

        {page === "prefs" && (
          <Prefs
            prefs={prefs}
            onDone={async p => {
              setPrefs(p);

              const r = await run(() =>
                api("/recommend", {
                  method: "POST",
                  body: p
                })
              );

              if (r) {
                setRecs(Array.isArray(r) ? r : []);
                go("recs");
              }
            }}
          />
        )}

        {page === "recs" && (
          <Recs
            recs={recs}
            prefs={prefs}
            go={go}
            run={run}
            onPick={async d => {
              const t = await run(() =>
                api("/itinerary", {
                  method: "POST",
                  body: {
                    destination_id: d.id,
                    days: prefs.days,
                    interests: prefs.interests,
                    travelers: prefs.travelers
                  }
                })
              );

              if (t) {
                setTrip(t);
                go("itin");
              }
            }}
          />
        )}

        {page === "itin" && (
          needTrip() || <Itin trip={trip} />
        )}

        {page === "route" && (
          needTrip() || <RoutePage trip={trip} run={run} />
        )}

        {page === "budget" && (
          needTrip() || <Budget trip={trip} prefs={prefs} />
        )}

        {page === "profile" && (
          <Profile
            user={user}
            trip={trip}
            run={run}
            go={go}
            open={t => {
              setTrip(t);
              go("itin");
            }}
          />
        )}

      </main>

      <footer className="footer">
        <div className="footer-brand">Wayfinder ✈</div>
        <p>Explore more. Worry less. Travel better.</p>
        <small>© 2026 Wayfinder AI Travel Planner</small>
      </footer>

    </div>
  );
}

// ==================================================
// HOME PAGE
// ==================================================

function Home({ go, user }) {
  const features = [
    {
      icon: "◈",
      title: "Recommendations",
      description:
        "Ranked by interests, budget, season and climate.",
      image:
        "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=1200&q=90"
    },
    {
      icon: "▦",
      title: "Day-by-day itinerary",
      description:
        "Morning, afternoon and evening plans with alternatives.",
      image:
        "https://images.unsplash.com/photo-1516483638261-f4dbaf036963?auto=format&fit=crop&w=1200&q=90"
    },
    {
      icon: "⌖",
      title: "Optimized route",
      description:
        "Shortest visiting order on an interactive map.",
      image:
        "https://images.unsplash.com/photo-1519501025264-65ba15a82390?auto=format&fit=crop&w=1200&q=90"
    }
  ];

  return (
    <>

      <section className="hero">

        <div className="hero-content">

          <span className="eyebrow">
            ✦ Plan Smarter. Travel Better.
          </span>

          <h1>
            Trips planned
            <br />
            around what you
            <br />
            <em>love.</em>
          </h1>

          <p>
            Tell us your budget, interests and trip length.
            We rank destinations, build a day-by-day plan
            and order every stop to cut backtracking.
          </p>

          <div className="hero-actions">

            <button
              className="cta"
              onClick={() => go("prefs")}
            >
              ✈ Plan a trip →
            </button>

            {!user && (
              <button
                className="ghost"
                onClick={() => go("auth")}
              >
                Create account
              </button>
            )}

          </div>

          <div className="hero-note">
            <span>✦</span> Your next adventure begins here.
          </div>

        </div>

        <div className="hero-gallery">

          <div className="gallery-decoration"></div>

          <TravelImage
            className="travel-img img-one"
            src="https://images.unsplash.com/photo-1516483638261-f4dbaf036963?auto=format&fit=crop&w=1400&q=90"
            alt="Italian coastal village"
            loading="eager"
          />

          <TravelImage
            className="travel-img img-two"
            src="https://images.unsplash.com/photo-1500530855697-b586d89ee34"
            alt="Mountain landscape"
            loading="eager"
          />

          <TravelImage
            className="travel-img img-three"
            src="https://images.unsplash.com/photo-1502602898657-3e91760cbb34?auto=format&fit=crop&w=1200&q=90"
            alt="Paris city"
            loading="eager"
          />

          <div className="flight-path">✈</div>

        </div>

      </section>

      <section className="feature-grid">

        {features.map(f => (
          <div className="feature-card" key={f.title}>

            <div className="feature-top">

              <div className="feature-icon">
                {f.icon}
              </div>

              <div>
                <h3>{f.title}</h3>
                <p>{f.description}</p>
              </div>

              <span className="feature-arrow">→</span>

            </div>

            <TravelImage
              src={f.image}
              alt={f.title}
              loading="lazy"
            />

          </div>
        ))}

      </section>

      <section className="bottom-banner">

        <div>
          <span>READY FOR YOUR NEXT ADVENTURE?</span>
          <h2>Let's make memories.</h2>
        </div>

        <button
          className="cta"
          onClick={() => go("prefs")}
        >
          Start planning →
        </button>

      </section>

    </>
  );
}

// ==================================================
// LOGIN AND REGISTER
// ==================================================

function Auth({ run, onLogin }) {
  const [mode, setMode] = useState("login");

  const [f, setF] = useState({
    name: "",
    email: "",
    password: ""
  });

  const submit = async e => {
    e.preventDefault();

    const u = await run(() =>
      api(mode === "login" ? "/login" : "/register", {
        method: "POST",
        body: f
      })
    );

    if (u) onLogin(u);
  };

  const change = k => e =>
    setF({
      ...f,
      [k]: e.target.value
    });

  return (
    <form
      className="form-card auth-card"
      onSubmit={submit}
    >

      <span className="eyebrow">
        WELCOME TO WAYFINDER
      </span>

      <h2>
        {mode === "login"
          ? "Welcome back!"
          : "Create your account"}
      </h2>

      <p className="muted">
        {mode === "login"
          ? "Log in and continue planning your next journey."
          : "Join us and start exploring the world."}
      </p>

      {mode === "register" && (
        <label>
          Full name

          <input
            required
            placeholder="Enter your name"
            value={f.name}
            onChange={change("name")}
          />
        </label>
      )}

      <label>
        Email address

        <input
          type="email"
          required
          placeholder="Enter your email"
          value={f.email}
          onChange={change("email")}
        />
      </label>

      <label>
        Password

        <input
          type="password"
          required
          minLength={6}
          placeholder="Enter your password"
          value={f.password}
          onChange={change("password")}
        />
      </label>

      <button className="cta full-width">
        {mode === "login"
          ? "Log in →"
          : "Create account →"}
      </button>

      <button
        type="button"
        className="text-button"
        onClick={() =>
          setMode(mode === "login" ? "register" : "login")
        }
      >
        {mode === "login"
          ? "Don't have an account? Register"
          : "Already have an account? Log in"}
      </button>

    </form>
  );
}

// ==================================================
// TRAVEL PREFERENCES
// ==================================================

function Prefs({ prefs, onDone }) {
  const [f, setF] = useState(
    prefs || {
      interests: ["heritage"],
      budget_per_day: 80,
      days: 3,
      travelers: 2,
      month: new Date().getMonth() + 1,
      climate: ""
    }
  );

  const toggle = i =>
    setF({
      ...f,
      interests: f.interests.includes(i)
        ? f.interests.filter(x => x !== i)
        : [...f.interests, i]
    });

  const number = k => e =>
    setF({
      ...f,
      [k]: e.target.value === "" ? "" : +e.target.value
    });

  return (
    <form
      className="form-card preferences-card"
      onSubmit={e => {
        e.preventDefault();

        onDone({
          ...f,
          climate: f.climate || ""
        });
      }}
    >

      <span className="eyebrow">
        PERSONALIZE YOUR JOURNEY
      </span>

      <h2>Plan your perfect trip</h2>

      <p className="muted">
        Tell us what you love. We'll help you find the right destination.
      </p>

      <label>What are you interested in?</label>

      <div className="chips">
        {INTERESTS.map(i => (
          <button
            type="button"
            key={i}
            className={
              "chip " +
              (f.interests.includes(i) ? "selected" : "")
            }
            onClick={() => toggle(i)}
          >
            {f.interests.includes(i) ? "✓ " : "+ "}
            {i}
          </button>
        ))}
      </div>

      <div className="form-grid">

        <label>
          Budget per person per day (USD)

          <input
            type="number"
            min="10"
            required
            value={f.budget_per_day}
            onChange={number("budget_per_day")}
          />

          <small>
            Approximately {money(f.budget_per_day)} per day
          </small>
        </label>

        <label>
          Trip length (days)

          <input
            type="number"
            min="1"
            max="14"
            required
            value={f.days}
            onChange={number("days")}
          />
        </label>

        <label>
          Number of travelers

          <input
            type="number"
            min="1"
            max="20"
            required
            value={f.travelers}
            onChange={number("travelers")}
          />
        </label>

        <label>
          Travel month

          <select
            value={f.month}
            onChange={number("month")}
          >
            {Array.from({ length: 12 }, (_, i) => (
              <option key={i} value={i + 1}>
                {new Date(2025, i).toLocaleString("en", {
                  month: "long"
                })}
              </option>
            ))}
          </select>
        </label>

      </div>

      <label>
        Preferred climate

        <select
          value={f.climate}
          onChange={e =>
            setF({
              ...f,
              climate: e.target.value
            })
          }
        >
          <option value="">No preference</option>

          <optgroup label="Temperature">
            <option value="hot">Hot and sunny</option>
            <option value="warm">Warm</option>
            <option value="mild">Mild and pleasant</option>
            <option value="temperate">Moderate / Temperate</option>
            <option value="cold">Cold</option>
            <option value="freezing">Freezing / Snowy</option>
          </optgroup>

          <optgroup label="Humidity and Rainfall">
            <option value="tropical">Tropical and humid</option>
            <option value="dry">Dry and arid</option>
            <option value="humid">Humid</option>
            <option value="rainy">Rainy / Monsoon</option>
          </optgroup>

          <optgroup label="Special Climate Preferences">
            <option value="coastal">Coastal and breezy</option>
            <option value="mountain">Mountain climate</option>
            <option value="desert">Desert climate</option>
            <option value="mediterranean">Mediterranean climate</option>
            <option value="subtropical">Subtropical climate</option>
          </optgroup>

        </select>
      </label>

      <button
        className="cta full-width"
        disabled={!f.interests.length}
      >
        Find destinations →
      </button>

    </form>
  );
}

// ==================================================
// DESTINATION LIST
// ==================================================

function Recs({ recs, prefs, onPick, run }) {
  const [q, setQ] = useState("");
  const [hits, setHits] = useState(null);

  const search = async e => {
    e.preventDefault();

    const r = await run(() =>
      api("/destinations?q=" + encodeURIComponent(q))
    );

    if (r) {
      setHits(Array.isArray(r) ? r : []);
    }
  };

  const list = hits !== null ? hits : recs;

  return (
    <section className="page-section">

      <span className="eyebrow">
        DISCOVER YOUR NEXT DESTINATION
      </span>

      <h2>Destinations for you</h2>

      <p className="muted">
        Explore places that match your travel interests and budget.
      </p>

      <form
        className="search-bar"
        onSubmit={search}
      >
        <input
          placeholder="Search city, country or interest..."
          value={q}
          onChange={e => setQ(e.target.value)}
        />

        <button className="cta">Search</button>
      </form>

      {!prefs && hits === null && (
        <div className="empty-state">
          <p>
            Set your preferences first, or search for a destination.
          </p>
        </div>
      )}

      <div className="destination-grid">

        {list.map(d => (
          <DestinationCard
            key={d.id}
            destination={d}
            prefs={prefs}
            onPick={onPick}
          />
        ))}

        {!list.length && (
          <div className="empty-state">
            No destinations found. Try a broader search.
          </div>
        )}

      </div>

    </section>
  );
}

// ==================================================
// DESTINATION IMAGE SEARCH
// ==================================================

async function fetchDestinationImage(destinationName, country) {
  const searchQuery =
    DESTINATION_IMAGE_QUERIES[destinationName] ||
    `${destinationName} ${country || ""} famous tourist attraction`;

  const searchParams = new URLSearchParams({
    action: "query",
    format: "json",
    origin: "*",
    generator: "search",
    gsrnamespace: "6",
    gsrsearch: searchQuery,
    gsrlimit: "10",
    prop: "imageinfo",
    iiprop: "url",
    iiurlwidth: "1200"
  });

  const response = await fetch(
    `https://commons.wikimedia.org/w/api.php?${searchParams}`
  );

  if (!response.ok) {
    throw new Error("Destination image search failed");
  }

  const data = await response.json();
  const pages = Object.values(data.query?.pages || {});

  const validExtensions = [
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
  ];

  const validPage = pages.find(page => {
    const title = (page.title || "").toLowerCase();
    const info = page.imageinfo?.[0];

    return (
      info?.thumburl &&
      validExtensions.some(ext => title.endsWith(ext))
    );
  });

  const info = validPage?.imageinfo?.[0];

  if (!info) {
    throw new Error("No suitable destination image found");
  }

  return info.thumburl || info.url;
}

// ==================================================
// DESTINATION CARD
// ==================================================

function DestinationCard({
  destination: d,
  prefs,
  onPick
}) {
  const [imageUrl, setImageUrl] = useState("");
  const [imageLoading, setImageLoading] = useState(true);
  const [imageFailed, setImageFailed] = useState(false);

  useEffect(() => {
    let cancelled = false;

    const loadImage = async () => {
      setImageLoading(true);
      setImageFailed(false);
      setImageUrl("");

      try {
        const url = await fetchDestinationImage(
          d.name,
          d.country
        );

        if (!cancelled) {
          setImageUrl(url);
          setImageLoading(false);
        }
      } catch (error) {
        console.error(
          `Image error for ${d.name}:`,
          error
        );

        if (!cancelled) {
          setImageFailed(true);
          setImageLoading(false);
        }
      }
    };

    loadImage();

    return () => {
      cancelled = true;
    };
  }, [d.name, d.country]);

  return (
    <div className="destination-card">

      <div className="destination-image">

        {imageUrl && !imageFailed && (
          <img
            src={imageUrl}
            alt={`${d.name} tourist destination`}
            loading="lazy"
            onError={() => {
              setImageFailed(true);
              setImageUrl("");
            }}
          />
        )}

        {imageLoading && (
          <div className="image-loading">
            <span className="image-spinner"></span>
            <p>Finding {d.name}...</p>
          </div>
        )}

        {imageFailed && (
          <div className="image-fallback">
            <span>✈</span>
            <p>{d.name}</p>
          </div>
        )}

        <div className="destination-image-overlay"></div>

        <span className="destination-image-title">
          {d.name}
        </span>

      </div>

      <div className="destination-body">

        <h3>{d.name}</h3>

        <p>{d.description}</p>

        {d.score != null && (
          <div className="match-info">
            <b>{d.score}% match</b>
            <span>
              About {money(d.est_daily_cost)}/day
            </span>
          </div>
        )}

        {d.matched?.length > 0 && (
          <p className="muted">
            Matches: {d.matched.join(", ")}
          </p>
        )}

        <button
          className="cta full-width"
          onClick={() => onPick(d)}
          disabled={!prefs}
        >
          Build itinerary →
        </button>

      </div>

    </div>
  );
}

// ==================================================
// ITINERARY
// ==================================================

function Itin({ trip }) {
  if (!trip?.days) return null;

  return (
    <section className="page-section">

      <span className="eyebrow">
        YOUR TRAVEL SCHEDULE
      </span>

      <h2>
        {trip.days.length} days in {trip.destination.name}
      </h2>

      {trip.weather ? (
        <div className="weather-card">

          <span>☀</span>

          <div>
            <b>Weather forecast</b>

            <p>
              {trip.weather.temperature_2m_min?.[0]}–
              {trip.weather.temperature_2m_max?.[0]}°C
              {" · "}
              {trip.weather.precipitation_probability_max?.[0]}%
              chance of rain
            </p>
          </div>

        </div>
      ) : (
        <p className="muted">
          Live weather is unavailable right now.
        </p>
      )}

      {trip.days.map(d => (
        <div className="day-card" key={d.day}>

          <div className="day-heading">
            <h3>Day {d.day}</h3>
            <span>{d.distance_km} km of travel</span>
          </div>

          {d.slots.map((s, i) => (
            <div className="slot" key={i}>

              <div className="timeline-dot"></div>

              <div className="slot-time">
                {s.slot}
              </div>

              <div className="slot-content">

                <h4>{s.attraction.name}</h4>

                <p>{s.attraction.description}</p>

                <small>
                  {s.attraction.visit_hours}h visit ·{" "}
                  {s.attraction.fee
                    ? money(s.attraction.fee)
                    : "Free"}
                </small>

                {i > 0 && (
                  <p className="muted">
                    {s.km_from_previous} km from previous stop
                  </p>
                )}

                {s.alternatives?.length > 0 && (
                  <p className="alternatives">
                    Alternatives:{" "}
                    {s.alternatives.map(a => a.name).join(", ")}
                  </p>
                )}

              </div>

            </div>
          ))}

        </div>
      ))}

    </section>
  );
}

// ==================================================
// ROUTE MAP
// ==================================================

function RoutePage({ trip, run }) {
  const el = useRef(null);
  const [info, setInfo] = useState(null);

  const pts = trip.days.flatMap(d =>
    d.slots.map(s => ({
      name: s.attraction.name,
      lat: s.attraction.lat,
      lon: s.attraction.lon,
      day: d.day
    }))
  );

  useEffect(() => {
    let map;
    let cancelled = false;

    setInfo(null);

    if (pts.length < 2 || !el.current) return;

    const createMap = async () => {
      const r = await run(() =>
        api("/route", {
          method: "POST",
          body: {
            points: pts
          }
        })
      );

      if (
        cancelled ||
        !r ||
        !el.current ||
        !r.order?.length
      ) {
        return;
      }

      setInfo(r);

      map = L.map(el.current).setView(
        [r.order[0].lat, r.order[0].lon],
        12
      );

      L.tileLayer(
        "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
          attribution: "© OpenStreetMap contributors"
        }
      ).addTo(map);

      const ll = r.order.map(p => [
        p.lat,
        p.lon
      ]);

      L.polyline(ll, {
        color: "#087d72",
        weight: 4
      }).addTo(map);

      r.order.forEach((p, i) => {
        L.marker([p.lat, p.lon])
          .addTo(map)
          .bindPopup(`${i + 1}. ${p.name}`);
      });

      map.fitBounds(ll, {
        padding: [30, 30]
      });
    };

    createMap();

    return () => {
      cancelled = true;

      if (map) {
        map.remove();
      }
    };
  }, [trip]);

  return (
    <section className="page-section">

      <span className="eyebrow">
        SMART TRAVEL NAVIGATION
      </span>

      <h2>Optimized route</h2>

      <p className="muted">
        Your places arranged in the most efficient visiting order.
      </p>

      {pts.length < 2 && (
        <p>
          At least two places are needed to optimize a route.
        </p>
      )}

      <div id="map" ref={el}></div>

      {info && (
        <div className="route-summary">

          <h3>Your optimized journey</h3>

          <p>
            Total distance: <b>{info.distance_km} km</b>
          </p>

          <p>
            Original distance: {info.original_km} km
          </p>

          <p>
            Distance saved:{" "}
            {Math.max(
              0,
              info.original_km - info.distance_km
            ).toFixed(1)} km
          </p>

          <table>
            <tbody>
              {info.order.map((p, i) => (
                <tr key={i}>
                  <td>{i + 1}. {p.name}</td>

                  <td>
                    {i > 0
                      ? `${info.legs[i - 1]} km`
                      : "Starting point"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

        </div>
      )}

    </section>
  );
}

// ==================================================
// BUDGET - USD + INR
// ==================================================

function Budget({ trip, prefs }) {
  const b = trip.budget || {};

  // User's daily budget is in USD.
  const dailyBudget = Number(
    prefs?.budget_per_day || 0
  );

  // Total allowed budget per person for the trip.
  const days = Number(
    trip.days?.length || prefs?.days || 1
  );

  const totalAllowedBudget =
    dailyBudget * days;

  // Estimated cost per person from backend.
  const estimatedPerPerson = Number(
    b.per_person || 0
  );

  // Compare USD with USD.
  const fitsBudget =
    estimatedPerPerson <= totalAllowedBudget;

  const difference =
    totalAllowedBudget - estimatedPerPerson;

  return (
    <section className="page-section">

      <span className="eyebrow">
        TRAVEL SMARTER
      </span>

      <h2>Your estimated budget</h2>

      <div className="budget-card">

        {/* TOTAL COST */}

        <div className="budget-total">

          <span>Total estimated cost</span>

          <h1>{money(b.total)}</h1>

          <small>
            For {trip.travelers || prefs?.travelers || 1} traveler(s)
          </small>

        </div>

        {/* EXPENSE BREAKDOWN */}

        <table>
          <tbody>

            {[
              ["Accommodation", b.stay],
              ["Food", b.food],
              ["Local transport", b.transport],
              ["Attraction fees", b.attractions]
            ].map(([k, v]) => (
              <tr key={k}>
                <td>{k}</td>
                <td>{money(v)}</td>
              </tr>
            ))}

            <tr className="table-total">
              <td>Total trip cost</td>
              <td>{money(b.total)}</td>
            </tr>

            <tr>
              <td>Estimated cost per person</td>
              <td>{money(b.per_person)}</td>
            </tr>

          </tbody>
        </table>

        {/* BUDGET COMPARISON */}

        {prefs && (
          <div className="budget-message">

            <h3>Budget comparison</h3>

            <p>
              Daily budget per person:{" "}
              <b>{money(dailyBudget)}</b>
            </p>

            <p>
              Trip duration:{" "}
              <b>{days} days</b>
            </p>

            <p>
              Total allowed budget per person:{" "}
              <b>{money(totalAllowedBudget)}</b>
            </p>

            <p>
              Estimated cost per person:{" "}
              <b>{money(estimatedPerPerson)}</b>
            </p>

            {fitsBudget ? (
              <div className="budget-status success">
                <h3>✓ Within your budget</h3>

                <p>
                  Your estimated trip cost is within your
                  selected budget.
                </p>

                <p>
                  Remaining budget:{" "}
                  <b>{money(difference)}</b>
                </p>
              </div>
            ) : (
              <div className="budget-status warning">
                <h3>⚠ Budget exceeded</h3>

                <p>
                  Your estimated trip cost exceeds your
                  selected budget.
                </p>

                <p>
                  Additional amount required:{" "}
                  <b>{money(Math.abs(difference))}</b>
                </p>

                <p>
                  Consider reducing your trip expenses
                  or duration.
                </p>
              </div>
            )}

          </div>
        )}

        <p className="muted">
          Exchange rate used: $1 = ₹{USD_TO_INR.toFixed(4)}.
          INR values are approximate.
        </p>

      </div>

    </section>
  );
}

// ==================================================
// SAVED TRIPS
// ==================================================

function Profile({
  user,
  trip,
  run,
  go,
  open
}) {
  const [trips, setTrips] = useState([]);

  const load = async () => {
    if (!user) return;

    const r = await run(() =>
      api("/trips", {
        token: user.token
      })
    );

    if (r) {
      setTrips(Array.isArray(r) ? r : []);
    }
  };

  useEffect(() => {
    load();
  }, [user]);

  if (!user) {
    return (
      <div className="empty-state">

        <h2>Log in to view your trips</h2>

        <button
          className="cta"
          onClick={() => go("auth")}
        >
          Log in →
        </button>

      </div>
    );
  }

  const save = async () => {
    if (!trip) return;

    const result = await run(() =>
      api("/trips", {
        method: "POST",
        token: user.token,
        body: {
          title: `${trip.destination.name}, ${trip.days.length} days`,
          payload: trip
        }
      })
    );

    if (result) {
      load();
    }
  };

  return (
    <section className="page-section">

      <span className="eyebrow">
        YOUR TRAVEL COLLECTION
      </span>

      <h2>My trips</h2>

      <p className="muted">
        {user.email}
      </p>

      {trip && (
        <button
          className="cta save-trip-btn"
          onClick={save}
        >
          + Save current trip
        </button>
      )}

      <div className="saved-trips">

        {trips.map(t => (
          <div
            className="saved-trip-card"
            key={t.id}
          >

            <span className="saved-trip-icon">
              ✈
            </span>

            <h3>{t.title}</h3>

            <small>{t.created_at}</small>

            <div className="trip-actions">

              <button
                className="ghost"
                onClick={() => open(t.payload)}
              >
                Open trip
              </button>

              <button
                className="delete-btn"
                onClick={async () => {
                  const r = await run(() =>
                    api("/trips/" + t.id, {
                      method: "DELETE",
                      token: user.token
                    })
                  );

                  if (r) {
                    load();
                  }
                }}
              >
                Delete
              </button>

            </div>

          </div>
        ))}

        {!trips.length && (
          <div className="empty-state">

            <h3>No saved trips yet</h3>

            <p>
              Plan a journey and save it here.
            </p>

          </div>
        )}

      </div>

    </section>
  );
}
