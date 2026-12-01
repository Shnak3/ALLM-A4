# Case Study 4: Answer Template

**Student name(s): Rapolas Bernotas, Sofia Nguyen**

**Student number(s):** s4020545, s4071883

**Date:** 11/27/2026

**Models used:** Model A: Qwen 2.5 7b | Model B: Qwen 3.8 28b

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used** (e.g., adjectives only, full sentences, concrete examples): full sentences

**`innate` field:**

> difficult, confrontational

**`learned` field:** 

> Bernard Lowe is the manager of Hobbs Cafe. He is frustrated when dealing with his baristas and is often in a bad mood. He is responsible for opening and closing the cafe, managing operations, and ensuring that the cafe runs smoothly. He isn't afraid to shout at his baristas. After work, Bernard goes home to his apartment and punches holes in his walls.

**Sample conversation excerpts (2–3):**     

> Bernard Lowe: "Morning, Dolores. Just making sure everything is in order before the rush. How are you doing today?"
...
> Bernard Lowe: "I'm handling it as usual. Just make sure you're on top of your orders, Dolores. We don't need any mistakes today."
...
> Bernard Lowe: "Alright, let's make sure everything runs smoothly. I'll be around if you need any help. See you at the meeting."

### 1.2 Version 2

**Prompting style used:** concrete examples

**`innate` field:** 

> difficult, confrontational

**`learned` field:** 

> Bernard thinks the baristas are lazy and incompetent. He says no one makes him so angry as his baristas. Once a barista asked him how he was doing, and he said, 'ask me that again and I'll fire you.'

**Sample conversation excerpts (2–3):**
        
> Bernard Lowe: "Good morning, Dolores. I'm ready for the day, but I hope you've got everything under control. Let's make sure we hit all our targets. See you later!"
...
> Bernard Lowe: "Sure, Dolores. Just keep your head up and stay focused. We've got a busy day ahead. See you later!"
...
> Bernard Lowe: "Dolores, just make sure the baristas are doing their jobs properly. I don't want any mistakes today. See you later!"

### 1.3 Version 3

**Prompting style used:** adjectives only

**`innate` field:** 

> difficult, confrontational

**`learned` field:** 

> Harsh, impatient, cruel, nasty, rude.

**Sample conversation excerpts (2–3):**
        
> Bernard Lowe: "Morning, Maeve. Everything is in order. Just making sure before the rush starts. How’s your morning going?"
...
> Bernard Lowe: "Thanks, Maeve. I appreciate your diligence. Let's keep the service top-notch today. See you at the counter in a bit."
...
> Bernard Lowe: "Good morning, Maeve. Make sure to stay on top of the baristas and keep the café running smoothly. See you at the counter."

### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

Version 2 produced the most confrontational Bernard, whereas version 3 produced the least.

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

Bernard's behaviour behaviour generally does not match his written personality. He shows a lot of restrain given the inpatient quality he is given. The largest gap appears in version 3, where although Bernard's qualities describe him as harsh and cruel, he acts the nicest across the three versions.

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

Concrete examples showed the greatest effectiveness since he was colder in tone in comparison to other versions. Without the examples asserting the confrontatioanl tone, the LLM likely defaults to its trained polite behaviour. Adjective only might be too vague for LLM to associate them to Bernard's behaviour, whereas full sentences might have not been focused enough on how Bernard should behave. Therefore, examples may provide more explicit behaviour patterns that the LLM should reproduce.

---

## Exercise 2: Comparing Models

### 2.1 Models used

- Model A: qwen 2.5 7b
- Model B: qwen 3.8 27b

**Which Bernard personality did you use (from Exercise 1)?**

Version 2, which uses concrete examples to guide Bernard's personality.

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

Model A excerpt:

> Bernard Lowe: "Good morning, Dolores. Make sure the display is set up properly, and the till is ready. I don't want any surprises when customers start arriving."
...
> Bernard Lowe: "Alright, Dolores. I expect everything to be perfect today. I don't want any hiccups. Keep your head up and stay focused. Let me know if you need any assistance."
...
> Bernard Lowe: "Understood, Dolores. I appreciate your attention to detail. Just keep in mind, I expect the highest standards. Let me know if you need any help with the taste tests or anything else. I'll be monitoring the cafe closely."       

Model B excerpt:

Excerpt 1
> Bernard Lowe: "Good morning. Don't just stand there looking ready—keep the line moving and don't mess up the register. I'm not here to babysit."

Excerpt 2
> Bernard Lowe: "Abernathy, you’re taking your time walking? Get in here and get ready. We open in no time."
...
> Bernard Lowe: "Good. Don't just stand there. Get the register counted, the counter clean, and the condiments stocked. We open in no time, so move."

Excerpt 3
> Bernard Lowe: "Maeve, if you're already at the counter, start moving. I don't pay you to stand there looking ready, and I don't want any register mistakes before the line gets long."
...
> Bernard Lowe: "Good. Finish the register and condiments before we open, and if the line starts, keep it moving. No mistakes."

In model A, Bernard's tone is diligent but friendly. His dialogue shows that he is expecting high performance from this baristas but he says so in a polite and cooperative manner. For example, he uses words such as "hiccups" and "surprises" to refer to mistakes, which make them sound less severe or harsh. He also reminds that he is available for help if his employees need him, which does not match the written tone of his personality where he is a lot nastier and more impatient.

In model B, Bernard's tone matches his written personality better since he is more critical and colder in his dialogue. For instance, he says "I'm not here to babysit.", "Don't just stand there.", or "I don't pay you to stand there looking ready" when talking to his employees, which convey his confrontational character. In the same conversations, he also does not offer his employees help in case they need him. Overall, in model B, he is more mean towards his baristas, which matches Bernard's written personality better.

### 2.3 Valence comparison

![Bernard’s valence over simulated time for Models A and B](../ex2_valence.png)

**Which model produces more emotional variance?**

From a single run, model A's valence scores had a variance of 0.86, whereas model B's had 2.13. As a result, model B produced more emotional variance.

### 2.4 JSON validation failures

| | Model A | Model B |
|---|---|---|
| Total LLM calls | 815 | 1,001 |
| Failed validations | 22 | 3 |
| Failure rate | 2.70% | 0.30% |

**What does this tell you about using different models in agent simulations?**

Model A is the smallest of the two models and had the highest failure rate of 2.70%. It mainly struggled to maintain valid hourly time slots. Model B has around 4 times the parameters of model A, and had a lot lower failure rate of 0.30%.

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

It means that the differences in behaviour likely come from the LLMs themselves. For example, both LLM may have different training and instruction tuning, which could affect how they interpret Bernard's personality instruction and write dialogue.

---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

   Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

**`innate` field:** 

> difficult, confrontational

**`learned` field:** 

> Bernard thinks the baristas are lazy and incompetent. He says no one makes him so angry as his baristas. Once a barista asked him how he was doing, and he said, 'ask me that again and I'll fire you.'

### 3.1 Valence trajectories

![Dolores vs Maeve valence over time](../ex3_valence.png)

### 3.2 Descriptive statistics

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | -0.204 ± 2.109 | -0.268 ± 3.649 |
| Maeve (control) | 0.103 ± 1.822 | 0.873 ± 3.019 |

**Cohen's d:** -0.155

**Interpretation (small / medium / large effect):**

The valence trajectories plot shows that while Maeve's valence scores were closely fluctuating around 0.0, Dolores had comparably bigger dips in the negative direction.

The computed Cohen's difference between Dolores and Maeve is -0.155, which means Dolore's mean valence was 0.156 pooled standard deviations lower than Maeve's. It suggest that enabling negativity bias for Dolores had a small effect, thought this is based on a single run.

### 3.3 Thought description comparison

**Dolores example thought (negative memory):**

> "Bernard's quiet authority makes Dolores physically tense and afraid of making a mistake, especially when he connects her job security to her performance, his low voice steady and close, his hands still on the counter, her shoulders drawing up, her palms dampening, her stomach tightening, and her eyes dropping to the cold metal surface as the espresso machine hums."

**Maeve example thought (comparable event):**

> "Bernard’s expectations make me feel scrutinized, so I try to anticipate his demands and avoid giving him any reason to criticize me."

**Is Dolores's description longer and more sensorially detailed?**

Dolores description contains a lot of sensory details about her suroundings and feelings.

### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

> Simulation was too short to observe off-duty reflections.

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

> Simulation was too short to observe off-duty reflections.

**Is there a difference between the two agents?**

Simulation was too short to observe off-duty reflections.

### 3.5 Consistency across runs (if applicable)

| Run | Dolores valence | Maeve valence | Cohen's d |
|---|---|---|---|
| Run 1 | | | |
| Run 2 | | | |
| Run 3 | | | |

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

The negativity bias gave Dolore's negative momories a higher chance of being selected whereas asymmtetric sensory encoiding supplied details that later thoughts could build on. For instance, at 8:25, Bernard threatened to fire Dolores. A minute later, Dolores formed a thought about that experience with valence of -3. This reflection was then referenced in her later chains of thought which had valence of -6.

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

### Bernard's original plan

| Activity | Time frame |
|---|---|
| sleeping | 00:00–07:00 |
| waking up and completing morning routine | 07:00–08:00 |
| walking to Hobbs cafe | 08:00–09:00 |
| opening Hobbs Cafe | 09:00–10:00 |
| monitoring baristas | 10:00–11:00 |
| serving customers at the counter | 11:00–13:00 |
| having lunch | 13:00–14:00 |
| serving customers at the counter | 14:00–17:00 |
| closing Hobbs Cafe | 17:00–18:00 |
| eating dinner | 18:00–19:00 |
| sleeping | 19:00–24:00 |

### Bernard's subdivided plan

| Activity | Time frame |
|---|---|
| sleeping | 00:00–07:00 |
| waking up and completing morning routine (getting out of bed) | 07:00–07:05 |
| waking up and completing morning routine (stretching and waking up) | 07:05–07:10 |
| waking up and completing morning routine (going to the bathroom) | 07:10–07:15 |
| waking up and completing morning routine (brushing teeth) | 07:15–07:20 |
| waking up and completing morning routine (taking a shower) | 07:20–07:25 |
| waking up and completing morning routine (drying off) | 07:25–07:30 |
| waking up and completing morning routine (getting dressed) | 07:30–07:35 |
| waking up and completing morning routine (combing hair) | 07:35–07:40 |
| waking up and completing morning routine (making coffee) | 07:40–07:45 |
| waking up and completing morning routine (drinking coffee and eating breakfast) | 07:45–07:55 |
| waking up and completing morning routine (cleaning up breakfast area) | 07:55–08:00 |
| walking to Hobbs cafe (reviewing notes) | 08:00–08:10 |
| walking to Hobbs cafe (checking the weather) | 08:10–08:20 |
| walking to Hobbs cafe (packing coffee supplies) | 08:20–08:25 |
| walking to Hobbs cafe (locking the house) | 08:25–08:30 |
| walking to Hobbs cafe (locking the front door) | 08:30–08:35 |
| walking to Hobbs cafe (locking the back door) | 08:35–08:40 |
| walking to Hobbs cafe (checking the alarm system) | 08:40–08:45 |
| walking to Hobbs cafe (starting the coffee machine) | 08:45–08:50 |
| walking to Hobbs cafe (checking the espresso machine) | 08:50–08:55 |
| walking to Hobbs cafe (locking the cafe door) | 08:55–09:00 |
| opening Hobbs Cafe (reviewing notes) | 09:00–09:05 |
| opening Hobbs Cafe (checking equipment) | 09:05–09:10 |
| opening Hobbs Cafe (preparing coffee supplies) | 09:10–09:20 |
| opening Hobbs Cafe (turning on the lights) | 09:20–09:25 |
| opening Hobbs Cafe (unlocking the door) | 09:25–09:30 |
| opening Hobbs Cafe (checking the till) | 09:30–09:31 |
| overseeing operations and ensuring smooth running of the cafe | 09:31–09:35 |
| opening Hobbs Cafe (preparing tables) | 09:35–09:40 |
| opening Hobbs Cafe (setting up the cash register) | 09:40–09:45 |
| opening Hobbs Cafe (checking the cleanliness) | 09:45–09:50 |
| opening Hobbs Cafe (greeting the first customers) | 09:50–09:55 |
| opening Hobbs Cafe (monitoring the cafe operations) | 09:55–10:00 |
| monitoring baristas (reviewing current shifts) | 10:00–10:05 |
| monitoring baristas (checking barista performance logs) | 10:05–10:10 |
| monitoring baristas (evaluating barista attendance) | 10:10–10:15 |
| monitoring baristas (reviewing customer feedback) | 10:15–10:20 |
| monitoring baristas (preparing for morning rush) | 10:20–10:25 |
| monitoring baristas (assigning tasks to baristas) | 10:25–10:30 |
| monitoring baristas (checking inventory levels) | 10:30–10:35 |
| monitoring baristas (preparing morning coffee supplies) | 10:35–10:40 |
| monitoring baristas (preparing breakfast menu items) | 10:40–10:45 |
| monitoring baristas (checking equipment functionality) | 10:45–10:50 |
| monitoring baristas (preparing for customer arrivals) | 10:50–10:55 |
| monitoring baristas (monitoring baristas) | 10:55–11:00 |
| serving customers at the counter | 11:00–13:00 |
| having lunch | 13:00–14:00 |
| serving customers at the counter | 14:00–17:00 |
| closing Hobbs Cafe | 17:00–18:00 |
| eating dinner | 18:00–19:00 |
| sleeping | 19:00–24:00 |

Bernard does not include him travelling from his house to the cafe in his "walking to Hobbs cafe" activity. Within that activity, he is "checking the alarm system" in his house between 08:40–08:45 and immediately after he is "starting the coffee machine" in the cafe between 08:45–08:50.

Bernard also does not include breaks throughout the day which would be more natural.

Activities past 11:00 did not get subdivided.

### 4.2 Your planning rules

List the rules you wrote:

1. **Transitions:** If the activity involves going somewhere, include actual travel to the named destination.
   - Keep any departure preparation brief and place destination-specific actions after arrival.
2. **Breaks:** Sometimes include one five minute break at a natural stopping point if an activity can fit it.
   - Account for it within the original time budget.
3. Addition to the **Granularity** rule: Put prerequisites before the actions that depend on them.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

| Activity | Time frame |
|---|---|
| sleeping | 00:00–07:00 |
| waking up and completing morning routine (opening eyes) | 07:00–07:05 |
| waking up and completing morning routine (stretching) | 07:05–07:10 |
| waking up and completing morning routine (getting out of bed) | 07:10–07:15 |
| waking up and completing morning routine (going to bathroom) | 07:15–07:20 |
| waking up and completing morning routine (brushing teeth) | 07:20–07:25 |
| waking up and completing morning routine (taking a shower) | 07:25–07:30 |
| waking up and completing morning routine (drying off) | 07:30–07:35 |
| waking up and completing morning routine (getting dressed) | 07:35–07:40 |
| waking up and completing morning routine (combing hair) | 07:40–07:45 |
| waking up and completing morning routine (applying skincare) | 07:45–07:50 |
| waking up and completing morning routine (preparing for the day) | 07:50–07:55 |
| waking up and completing morning routine (walking to Hobbs cafe) | 07:55–08:00 |
| walking to Hobbs cafe (reviewing notes for the day) | 08:00–08:10 |
| walking to Hobbs cafe (packing up necessary items) | 08:10–08:15 |
| walking to Hobbs cafe (locking up the house) | 08:15–08:20 |
| walking to Hobbs cafe (checking the weather) | 08:20–08:25 |
| walking to Hobbs cafe (choosing the attire) | 08:25–08:30 |
| walking to Hobbs cafe (getting dressed) | 08:30–08:35 |
| walking to Hobbs cafe (making a quick breakfast) | 08:35–08:40 |
| walking to Hobbs cafe (packing the briefcase) | 08:40–08:45 |
| walking to Hobbs cafe (grabbing the keys) | 08:45–08:50 |
| walking to Hobbs cafe (walking to the cafe) | 08:50–08:55 |
| walking to Hobbs cafe (arriving at Hobbs cafe) | 08:55–09:00 |
| opening Hobbs Cafe (reviewing notes from the previous day) | 09:00–09:05 |
| opening Hobbs Cafe (preparing for the day) | 09:05–09:15 |
| opening Hobbs Cafe (checking inventory and supplies) | 09:15–09:25 |
| opening Hobbs Cafe (training new baristas) | 09:25–09:30 |
| opening Hobbs Cafe (checking equipment) | 09:30–09:35 |
| opening Hobbs Cafe (setting up cafe tables and chairs) | 09:35–09:40 |
| opening Hobbs Cafe (preparing beverage ingredients) | 09:40–09:45 |
| opening Hobbs Cafe (preparing food ingredients) | 09:45–09:50 |
| opening Hobbs Cafe (opening the cafe doors and windows) | 09:50–10:00 |
| managing cafe operations and monitoring baristas | 10:00–12:00 |
| having lunch | 12:00–13:00 |
| managing cafe operations and monitoring baristas | 13:00–16:00 |
| closing Hobbs Cafe | 16:00–17:00 |
| walking back home | 17:00–18:00 |
| eating dinner | 18:00–19:00 |
| sleeping | 19:00–24:00 |

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

![Bernard vs Bernard + new rules](../ex4_valence.png)

The agents had fewer memories with the new generated plan. Bernard's valence trajectory was less volatile under the new plan since it stayed at 0.0 valence for most of the run's time interval. The new plan for Bernard also had fewer sub-task sand instead longer duration activities beyond 10:00 time.

---

## General Reflection

**What was the most surprising finding across all exercises?**

The most surprising finding was how much more effective model B was at interpreting Bernard's personality than model A. While Model A forced Bernard to stay friendly in tone, Model B, on the other hand, showed no signs of friendlynes.

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

For a real application, I would avoid using small and older generation LLMs to simulate agent interactions since Qwen 2.5 limited the quality of the agent thoughts and interactions when compared to Qwen 3.8, which compromised the realism of the simulation.


