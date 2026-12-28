# Ex08 Event Registration Web Application
## Date:

## AIM:
To design, develop and deploy a web application for event registration using Figma UI tool.

## UI DESIGN TOOL:
Figma

## DESIGN STEPS:

### Step 1:
Use frames to represent screens or sections.

### Step 2:
Add column grids for consistent spacing and alignment.

### Step 3:
Insert shapes, text, buttons, and icons.

### Step 4:
Use Auto Layout for flexible, responsive design.

### Step 5:
Define color, text, and effect styles globally for consistency.

### Step 6:
Name layers logically and group related elements.

### Step 6:
Link frames to show navigation or interactions.

### Step 7:
Select the specific frame while generating code using Anima plugin.

## CODE:



      {% load static %}
     <!DOCTYPE html>
     <html lang="en">
      <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TechNova 2026 | Event Registration</title>
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
     </head>
    <body>
    <header class="navbar">
        <div class="container nav-content">
            <a href="{% url 'index' %}" class="logo">TechNova<span>2026</span></a>
            <nav>
                <a href="#about">About</a>
                <a href="#schedule">Schedule</a>
                <a href="#register">Register</a>
                <a href="{% url 'participant_list' %}" class="nav-pill">Attendees ({{ total_count }})</a>
            </nav>
        </div>
    </header>

    <section class="hero">
        <div class="container hero-grid">
            <div class="hero-text">
                <span class="badge">Annual Innovation Summit</span>
                <h1>Build the Future of Web &amp; UI Design</h1>
                <p>Join developers, designers, and innovators for a full day of hands-on workshops, live product demos, and networking.</p>
                <div class="event-meta">
                    <div class="meta-item">
                        <strong>Date</strong>
                        <span>October 24, 2026</span>
                    </div>
                    <div class="meta-item">
                        <strong>Time</strong>
                        <span>09:30 AM – 04:30 PM</span>
                    </div>
                    <div class="meta-item">
                        <strong>Venue</strong>
                        <span>Main Auditorium, Innovation Block</span>
                    </div>
                </div>
                <a href="#register" class="btn btn-primary">Reserve Your Seat</a>
            </div>
        </div>
    </section>

    <section id="about" class="section">
        <div class="container">
            <h2 class="section-title">Event Highlights</h2>
            <div class="cards-grid">
                <div class="card">
                    <h3>UI/UX &amp; Figma Systems</h3>
                    <p>Learn how to translate Figma wireframes and design tokens into responsive web interfaces.</p>
                </div>
                <div class="card">
                    <h3>Full-Stack Web Engineering</h3>
                    <p>Build scalable web applications with clean HTML, CSS, JavaScript, and Django backends.</p>
                </div>
                <div class="card">
                    <h3>Live Project Showcase</h3>
                    <p>Present prototypes, get feedback from mentors, and network with fellow builders.</p>
                </div>
            </div>
        </div>
    </section>

    <section id="schedule" class="section section-alt">
        <div class="container">
            <h2 class="section-title">Event Schedule</h2>
            <div class="schedule-list">
                <div class="schedule-item">
                    <span class="time">09:30 AM</span>
                    <div>
                        <h4>Check-in &amp; Welcome Keynote</h4>
                        <p>Opening remarks and overview of the summit tracks.</p>
                    </div>
                </div>
                <div class="schedule-item">
                    <span class="time">11:00 AM</span>
                    <div>
                        <h4>Workshop: Designing in Figma</h4>
                        <p>Creating wireframes, components, and interactive user flows.</p>
                    </div>
                </div>
                <div class="schedule-item">
                    <span class="time">02:00 PM</span>
                    <div>
                        <h4>Workshop: Django &amp; Frontend Integration</h4>
                        <p>Connecting responsive HTML/CSS/JS forms to a database.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <section id="register" class="section">
        <div class="container form-container">
            <div class="form-card">
                <h2>Event Registration</h2>
                <p class="form-subtitle">Fill in your details below to receive your digital entry pass.</p>

                {% if messages %}
                    {% for message in messages %}
                        <div class="alert alert-error">{{ message }}</div>
                    {% endfor %}
                {% endif %}

                <div id="clientError" class="alert alert-error hidden"></div>

                <form id="registrationForm" method="POST" action="{% url 'index' %}" novalidate>
                    {% csrf_token %}
                    <div class="form-group">
                        <label for="full_name">Full Name *</label>
                        <input type="text" id="full_name" name="full_name" placeholder="Enter your full name" value="{{ form_data.full_name|default:'' }}" required>
                    </div>

                    <div class="form-group">
                        <label for="email">Email Address *</label>
                        <input type="email" id="email" name="email" placeholder="you@example.com" value="{{ form_data.email|default:'' }}" required>
                    </div>

                    <div class="form-group">
                        <label for="phone">Phone Number *</label>
                        <input type="tel" id="phone" name="phone" placeholder="10-digit mobile number" value="{{ form_data.phone|default:'' }}" required>
                    </div>

                    <div class="form-group">
                        <label for="organization">College / Organization *</label>
                        <input type="text" id="organization" name="organization" placeholder="Your institution or company" value="{{ form_data.organization|default:'' }}" required>
                    </div>

                    <div class="form-group">
                        <label for="ticket_type">Pass Category *</label>
                        <select id="ticket_type" name="ticket_type">
                            <option value="General Pass">General Pass (Free)</option>
                            <option value="Student Pass">Student Pass (Free)</option>
                            <option value="VIP Workshop Pass">VIP Workshop Pass</option>
                        </select>
                    </div>

                    <button type="submit" class="btn btn-primary btn-block">Complete Registration</button>
                </form>
            </div>
        </div>
    </section>

    <footer class="footer">
        <div class="container">
            <p>&copy; 2026 TechNova Event Portal. Built with HTML, CSS, JavaScript &amp; Django.</p>
        </div>
    </footer>

    <script src="{% static 'js/script.js' %}"></script>
    </body>
      </html>


## OUTPUT:
<img width="1551" height="785" alt="Screenshot 2026-12-10 111350" src="https://github.com/user-attachments/assets/df2ded61-ac85-4831-bd1b-1356651d337c" />


## RESULT:
The program to design, develop and deploy a web application for event registration using Figma UI tool is completed successfully.
