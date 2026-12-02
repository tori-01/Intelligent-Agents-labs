## 2. PEAS Table – Campus Info Bot

| Component | Description |
|---|---|
| **Performance Measure** | Accuracy of answers, response time, relevance of information, and student satisfaction. |
| **Environment** | University department, students, offices, staff members, office hours, and departmental information. |
| **Actuators** | Displays answers in the terminal, provides office locations, opening hours, and staff contact details. |
| **Sensors** | Receives student queries through terminal input and accesses stored departmental information. |

## 3. Environment Classification

| Property | Classification | Justification |
|---|---|---|
| **Observability** | Fully Observable | The bot has access to the stored information needed to answer student queries. |
| **Determinism** | Deterministic | The same query and stored information produce the same response. |
| **Episodic/Sequential** | Episodic | Each query is handled independently without depending on previous interactions. |
| **Static/Dynamic** | Static | The environment does not change while the bot processes a query. |
| **Discrete/Continuous** | Discrete | The bot receives text queries and produces distinct text responses. |
| **Single-Agent/Multi-Agent** | Single-Agent | The bot operates independently as a single intelligent agent. |