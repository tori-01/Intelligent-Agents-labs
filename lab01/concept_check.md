# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

_Your answer:_
Performance measure:
Correct items and prices are detected and charged
Checkout is fast and easy to use
Theft or payment errors are minimized
Customer satisfaction and machine uptime are high

Environment:
Supermarket store
Customers, shopping items, barcode labels, and shopping bags
Conveyor/bagging area, scales, barcode scanner, payment terminal, and nearby store staff

Actuators:
Touchscreen display and speaker for prompts
Barcode scanner and payment interface
Printer for receipts
Bagging-area controls and alarm or assistance notification
Lock or stop mechanism for restricted checkout operations

Sensors:
Barcode scanner
Weight scale in the bagging area
Cameras, card/contactless-payment reader, and cash handling system
Item and payment-status sensors
Customer or store-staff identification sensors, if available

## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.

_Your answer:_
The Campus Info Bot operates in a sequential environment.
Each interaction is not necessarily independent: the bot may need to remember the conversation context, a user’s current location, previously requested information, or an incomplete query. For example, if a student asks, “Where is the library?” and then “What are its opening hours?”, the bot must remember what “its” refers to. These dependencies between actions and responses make the environment sequential rather than episodic.

## Q3. Which part of an LLM agent plays the role of the percept sequence?

_Your answer:_
Context window

## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.

_Your answer:_
It may be considered irrational relative to its own knowledge, but rationality depends on the available evidence.
The agent acted on incorrect or outdated beliefs and could not know that the office had moved.
If it had no reliable way to update or verify the facts block, giving the location was reasonable based on the information it had.
However, if freshness checks or updated sources were available, using stale data was irrational because the agent failed to act in accordance with the evidence it should have used.
Overall, the agent was not necessarily making an irrational decision; it was operating from incorrect beliefs. The mistake is a knowledge defect or data-staleness problem, while irrationality would be failing to reason appropriately with the available information.
