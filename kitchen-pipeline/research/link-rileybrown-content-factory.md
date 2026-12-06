# Riley Brown X post and article: content factories

Source: https://x.com/rileybrown/status/2122427603089068117 (via ScrapeCreators v1_twitter_tweet, no trim). The article body ("Content Factories and the Rise of Agentic Editing") was in the tweet result, so Firecrawl was not needed. The article is about 1,000 words, conceptual, and contains no prompts, file names, tool lists or numbers for a video pipeline.

Post text, paraphrased: video editing is following the path AI coding took in 2025-26; top programmers build "software factories" instead of writing code; people who understand video, brand and story will build content factories.

## 1. The factory structure
The article gives no numbered stages for a content factory. It describes the software factory it uses as the model, and then a loose content version.

Software factory (as the author describes it):
- A person writes a clear description of what they want.
- Several AI workers build different parts at the same time.
- Other AI workers test what was built.
- Anything broken is sent back before the human sees it.
- When something fails, the person writes a rule so the factory never repeats the mistake, so it improves with use.
- The human acts as a director coordinating agents and a token budget.

Content factory (the author's version, stated at a high level):
- A system that produces high quality content at scale and gets better over time.
- A human sits at the center (the face, voice and story); the rest, apart from real-camera footage, is "just code".
- A creative director first captures the creator or company story: who they are, what they believe, how they talk, what they would never say, and what viewers should feel.
- That director builds a part-human, part-AI team that turns the story into every format at once: long-form video, shorts, podcasts, newsletters, posts.
- Key premise: an editing timeline is a text file of instructions (clip in and out times, titles, audio levels), so editing becomes prompting, and AI should do most of that prompting from a set of rules.
- Warning: the factory only multiplies the value at the center ("0 x 0 = 0").

## 2. Files the author keeps
None are named. The only file-like concept is the timeline as a text file referencing clips. The nearest thing to a knowledge log is the idea of writing down a rule after each failure; no file name or format is given. No config, skills, memory or brand files are named. The "story of the creator or company" is described as something the director must understand, not as a file.

## 3. Agent roles and tools
- Roles named: workers that build parts in parallel, workers that test, and a human director/creative producer. No role names beyond that.
- Tools named: Claude Code and Codex as the chat interface editors would use; Premiere Pro and DaVinci Resolve as the traditional timeline tools (compared to an IDE). 
- Models named: only "Fable 5.2", said to have edited a friend's whole YouTube video from a single prompt (the friend's second video, on pace for over 2M views). No model is assigned to specific roles.

## 4. Review and quality loops
- In the software analogy: AI testers check builds, failures go back to the builders before the human sees them, and the human converts each failure into a standing rule.
- For content, no review step, judge, criteria file or failure routing is described. The article only says the human director keeps taste, brand and story and may open the timeline when something goes wrong.

## 5. Editing and post-production methods
No libraries, effects or code tools are named. The only method is the idea that timeline edits are small numeric text changes:
- Moving a keyframe changes one number (zoom start 0:02 to 0:03).
- Trimming changes two timestamps.
- Adding a cross dissolve adds one short line (half a second).
A single prompt example is given: asking Claude Code to look at the day's camera footage and make a brand-building vlog.

## 6. Numbers given
- Claude Code may work 30 minutes to 3 hours on such a prompt and return a coherent video "sometimes".
- Predictions: manual editing will feel insane in 18 months; little changes in the next 3 months; an inflection point within 12 months.
- Software factories were not really a thing 9 months ago.
- Example video: on pace for over 2M views.
- No costs, token budgets, or output volumes for a factory.

## 7. Links the article points to
- https://www.youtube.com/watch?v=WPj3aQ-xxpI&t=40s (attached to the example video made by Muhammad Zulali).
- The article also promises future newsletters on AI workflows for social growth. No other links.

## Note on this lookup
Another file I read from the scratch folder during the run showed a different article (a 2.5D cartoon course) that did not match the tweet data; I discarded it and used only the tweet JSON above.
