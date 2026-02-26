<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Smart Expense Tracker – Hackathon Project</title>
  <style>
    body { font-family: Arial, sans-serif; margin:0; background:#f5f5f5; }
    header { background:#2a5298; color:#fff; padding:16px; text-align:center; }
    main { max-width:900px; margin:20px auto; background:#fff; padding:20px; border-radius:8px; }
    h2 { margin-top:24px; }
    ul { line-height:1.6; }
    .highlight { background:#eef3ff; padding:10px; border-radius:6px; }
  </style>
</head>
<body>
  <header>
    <h1>Smart Expense Tracker with Data Analytics</h1>
    <p>Hackathon Project</p>
  </header>

  <main>
    <section id="background">
      <h2>Background</h2>
      <p>
        Individuals often struggle to understand where their money goes each month.
        Traditional tracking methods like paper notes or plain bank statements do not
        give clear insights into spending patterns. This leads to unplanned overspending
        and difficulty in following a budget.
      </p>
      <p>
        A smart, visual expense tracker can make it easier to record daily expenses,
        categorize them, and see spending summaries at a glance.
      </p>
    </section>

    <section id="problem">
      <h2>Problem Statement</h2>
      <p class="highlight">
        Create a personal expense tracking web application that allows users to
        securely log in, record and categorize expenses, and view visual analytics
        of their monthly spending. The system should generate alerts when the
        user’s total expense crosses a predefined monthly budget limit.
      </p>
    </section>

    <section id="features">
      <h2>Expected Features</h2>
      <ul>
        <li><b>User authentication</b> – each user has a private dashboard.</li>
        <li><b>Add / edit / delete expenses</b> with date, category, description, and amount.</li>
        <li><b>Monthly expense categorization</b> – filter data by month and year.</li>
        <li><b>Chart‑based analytics dashboard</b> – visualize spending by category.</li>
        <li><b>Budget limit alerts</b> – warn when spending crosses the monthly budget.</li>
      </ul>
    </section>

    <section id="tech">
      <h2>Tech Stack</h2>
      <ul>
        <li><b>Frontend</b>: HTML, CSS, JavaScript</li>
        <li><b>Backend</b>: Python (Flask) – optional if you only demo frontend</li>
        <li><b>Storage</b>: LocalStorage / Database for expense records</li>
        <li><b>Concepts</b>: CRUD operations, data aggregation, visualization</li>
      </ul>
    </section>
  </main>
</body>
</html>