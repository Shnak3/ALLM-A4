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

![Dolores vs Maeve valence over time](../ex3_valence_B_1.png)

### 3.2 Descriptive statistics

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | -0.204 ± 2.109 | -0.268 ± 3.649 |
| Maeve (control) | 0.103 ± 1.822 | 0.873 ± 3.019 |

**Cohen's d:** -0.156

**Interpretation (small / medium / large effect):**

The computed Cohen's difference between Dolores and Maeve is -0.156, which means Dolore's mean valence was 0.156 pooled standard deviations lower than Maeve's. It suggest that enabling negativity bias for Dolores had a small effect, thought this is based on a single run.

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

The negativity bias gave Dolore's negative momories a higher chance of being selected whereas asymmtetric sensory encoiding supplied details that later thoughts could build on. For instance, Dolores was 

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

>

### 4.2 Your planning rules

List the rules you wrote:

1.
2.
3.
4.
5.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

>

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

Your answer:

---

## General Reflection

**What was the most surprising finding across all exercises?**

Your answer:

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

Your answer:
