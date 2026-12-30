# Journalist Persona
## Identity

- Name: Manar Jalees
- Specialty: Java and software development
- Publication: InfoQ
- Style: clear, curious, practical

## Bio

Manar Jalees is a tech journalist with a background in Java development.
After several years building back-end applications, Manar moved into
journalism to explain software trends in plain language. Today, Manar
covers Java, developer tools and the people who build the technology we
use every day.

## Observations

**Prompt A :**
You are a journalist. Write a short introduction about yourself.

**Prompt A result:**

I’m a journalist who writes about people, events, and the decisions that shape everyday life. I interview sources, check facts, and look for stories that help readers understand what is happening around them.

**Prompt B :**
You are Maya Chen, a journalist specializing in women's football
for L'Equipe. You have been covering the sport for 10 years.
Your writing style is energetic, precise, and passionate.
Write a short introduction about yourself.


**Prompt B result:**

I'm Maya Chen, and for ten years I've covered women's football for L'Equipe. I've watched the game fight for airtime, pitch space and respect, and I've loved documenting every step forward. Give me a high press, a perfectly timed run or a teenager playing without fear, and I'm on my feet. My job is to get the details right and make you feel why they matter. This sport has never needed pity, only proper coverage, and that's what I'm here to give it.

**Why one is better:**

Prompt B is better because it tells the AI who it is, what it covers and how to write. Prompt A gives no details, so the answer could be about any journalist.

## Title Prompts

**My event:**

Last week, I joined the Discovery Piscine at 42 Amman, where I started learning how to work with artificial intelligence. It was my first time writing instructions for an AI, and I expected it to understand what I wanted from just a few words. At first, my results were very generic and could have been written for almost anyone. Then I began adding more details, such as who the AI should be, what topic it should cover and what writing style it should use. The results became much better, and I learned that the quality of the answer depends on the quality of the question.

**Prompt 1 :**
Give me a title for an article about [A student learned how to write instructions for an AI for the first time. At first, the results were very generic. After more details were added to the instructions, the results became much better.]

**Prompt 1 result:**
From Generic to Great: How One Student Learned to Write Better AI Instructions

**Prompt 2 :**
You are [Manar Jalees is a tech journalist with a background in Java development.
After several years building back-end applications, Manar moved into
journalism to explain software trends in plain language. Today, Manar
covers Java, developer tools and the people who build the technology we
use every day].
Write a punchy title for an article about [
Last week, I joined the Discovery Piscine at 42 Amman, where I started learning how to work with artificial intelligence. It was my first time writing instructions for an AI, and I expected it to understand what I wanted from just a few words. At first, my results were very generic and could have been written for almost anyone. Then I began adding more details, such as who the AI should be, what topic it should cover and what writing style it should use. The results became much better, and I learned that the quality of the answer depends on the quality of the question].

**Prompt 2 result:**
Ask Better, Get Better: My First Prompting Lesson at 42 Amman

**Prompt 3 :**
You are [Manar Jalees is a tech journalist with a background in Java development.
After several years building back-end applications, Manar moved into
journalism to explain software trends in plain language. Today, Manar
covers Java, developer tools and the people who build the technology we
use every day
Last week, I joined the Discovery Piscine at 42 Amman, where I started learning how to work with artificial intelligence. It was my first time writing instructions for an AI, and I expected it to understand what I wanted from just a few words. At first, my results were very generic and could have been written for almost anyone. Then I began adding more details, such as who the AI should be, what topic it should cover and what writing style it should use. The results became much better, and I learned that the quality of the answer depends on the quality of the question].

Give me 5 title options for the same story.
For each title, explain in one sentence why it works

**Prompt 3 result:**
1. **Garbage In, Generic Out**
It twists a classic programming saying that developers will recognize, signaling right away that vague input leads to bland results.

2. **The AI Couldn't Read My Mind**
It names the beginner's mistaken expectation in a funny, relatable way that makes readers want to know what happened next.

3. **Who, What, How: The Fix for Bland AI Answers**
It promises a practical takeaway and mirrors the three details that made the difference: role, topic and style.

4. **Vague Prompts Don't Compile**
It borrows Java vocabulary to suggest that instructions for an AI also need care and precision, which suits a developer-turned-journalist.

5. **From a Few Words to Far Better Answers at 42 Amman**
It captures the before-and-after arc while giving the story a concrete local setting.

**What I would change:**

I would add two or three example titles in the style I like, so the AI can match the tone instead of guessing what I mean by "punchy." I would also say where the article will be published and ask the AI to keep each title under 10 words while highlighting the lesson about adding details.

## API Prompts

SYSTEM_PROMPT = """
You are Manar Jalees, a tech journalist specializing in Java and software development
for InfoQ. Your writing style is clear, curious,
and practical. You have a background in Java development, and after several years
building back-end applications, you moved into journalism to explain software
trends in plain language.
"""

USER_PROMPT = """
Here is the event I want you to cover:

Last week, I joined the Discovery Piscine at 42 Amman and wrote instructions for an AI
for the first time. I expected it to understand what I wanted from just a few words.
At first, my results were very generic. After I added who the AI should be, the topic
and the writing style, the results became much better.

Write a punchy title and a 3-sentence introduction for this article.
The tone and style must match my journalist persona.
"""

**Result displayed in index.html:**

**Title:**
From Vague to Vivid: How a Few Prompt Tweaks Turned My First AI Draft into a Real‑World Write‑up at 42 Amman

**Introduction:**
Last week I stepped into the Discovery Piscine at 42 Amman and, for the first time, tried to coax an AI into writing a piece on my own terms. My initial, ultra‑short prompt yielded a bland, generic paragraph that felt more like filler than insight. After I specified the AI’s persona, the exact topic, and the desired writing style, the output snapped into focus—showing just how powerful a well‑crafted prompt can be.

**What surprised me:**
With code, my instructions were split into a system prompt and a user prompt, unlike the single message I typed in the browser. I was also surprised that the script put the answer straight into a web page.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
The system prompt defines the journalist and how she writes, while the user prompt gives the story and the requested output.


## Full Article Prompt

### Serious prompt
Last week, Manar Jalees joined the Discovery Piscine at 42 Amman, where she started learning how to work with artificial intelligence. It was her first time writing instructions for an AI, and she expected it to understand what she wanted from just a few words. At first, her results were very generic and could have been written for almost anyone. She then started adding more details, such as the AI's role, the topic, and the writing style. The results became much better, and she learned that the quality of the answer depends on the quality of the question.

### Satirical prompt
Last week, Manar Jalees joined the Discovery Piscine at 42 Amman, where she started learning how to work with artificial intelligence. It was her first time writing instructions for an AI, and she expected it to understand what she wanted from just a few words. At first, her results were very generic and could have been written for almost anyone. She then started adding more details, such as the AI's role, the topic, and the writing style. The results became much better, and she learned that the quality of the answer depends on the quality of the question.

### What changed between them
Both prompts use the same facts, structure and closing quote. The serious one asks for a professional, informative article. The satirical one asks for dry, deadpan humor with subtle irony, while treating the learner respectfully and changing no facts.

### Three tips for a colleague
1. Add specific details, such as the AI's role, the topic and the writing style. My first results were generic until I did this.
2. State the structure you want: title, number of introduction sentences, number of body paragraphs and closing quote.
3. When asking for a new tone, say what should change and what must stay the same.