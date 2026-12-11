# Chapter 4: Complexity

April 2191, Lizhou Historical Archives.

The Lizhou Historical Archives stood on the eastern outskirts of Lizhou, a four-story square building with a tin roof that scorched under the sun and drummed under the rain. Entry required passing two checkpoints: the first checked credentials, the second checked personal effects. Cheng Yan's ruler, carried in his trouser pocket, was stopped at the second checkpoint and registered for half an hour.

What he needed was on Sublevel 2.

Three hundred years, sixty-two counties, more than eighteen hundred documents. He had submitted a list in advance; the storeroom retrieved items according to the list. The storeroom was climate-controlled at eighteen degrees Celsius; entrants had to put on a gray-white smock.

The storeroom administrator was surnamed Wen, in his fifties, moving lightly and speaking more softly still. He stacked the case boxes for the sixty-two counties on the reading table in three rows of twenty-one each. The boxes were all the same hard cardboard, with handwritten labels on the sides.

Cheng Yan began with the first box.

He was calculating complexity: for each county, over three hundred years, how many nodes were functionally irreplaceable.

Shang Shuo had said this could not be done with an abacus; one had to consult the assignment lists.

The assignment lists recorded what had to be done each year, one task per line. The prefecture-level lists were bound by year, the thickest running to more than forty volumes. Cheng Yan stayed on Sublevel 2 for seventeen days, nine hours a day, leaving only twice.

He first set the rule: how many assignments a county had per year, and how many of them required judgment—only those requiring judgment counted as nodes; routine matters did not.

To distinguish judgment from routine, he consulted the county's seal register for that year. The register listed standard formats for each type of official document. If a format had blanks, required entering numbers, or offered selections, it required judgment; if it was fixed, it was routine.

The first county was Mianzhou. In his first county, over ten years, more than thirty-seven hundred assignments, leaving forty-one requiring judgment.

The seventh, Yuanzhou, left thirty-eight.

The nineteenth county, he came to a staffing table. The staffing table was one sheet per year, on old lined official paper, copied in a fine hand.

One column read "yamen runners."

Cheng Yan counted them: eleven.

He looked up at the two stacks of boxes on either side, then bowed his head again.

Eleven.

He copied the eleven onto a sheet, then checked them against that year's assignment list from start to finish. When he was done, all eleven matched.

He closed the ten years of judgment items for Mianzhou and moved to the next county. The twentieth county after the nineteenth left thirty-nine; the twenty-first, thirty-six.

In seventeen days he processed sixty-four counties, an average of three days per county.

By the time he reached the sixty-second, it was dark; the reading room lights were automatic, dimming a notch when people left. He entered the final county's figures into the table and re-sorted the sequence.

From Mianzhou to Quzhou in the far west, over three hundred years, sixty-two counties—he had calculated the node count for every year.

He plotted these numbers on graph paper. The horizontal axis was years, the vertical axis was node count.

It was not an exponential curve.

For the first two hundred years it was nearly flat, hovering between 34 and 41, one number per year, no discernible direction. In the last hundred years it began to rise, though not rapidly.

Cheng Yan took the graph paper to Shang Shuo's studio.

——

Shang Shuo's studio was in an alley outside the north gate of the archives; the ground floor was a bookbinder's shop, the second floor his own room. The stairs were narrow, and on the left wall going up were marks left by guests over the years, the highest inscribed "2209."

He was fifty-five, a historian of ancient institutions, half his hair white and neatly combed. When he opened the door for Cheng Yan he held a pair of tweezers, mending a torn sheet of paper.

"You're here." He made a sound of acknowledgment.

"I brought the numbers."

"Leave them there for now," Shang Shuo said. "Wait till I finish mending this one."

He mended for about ten minutes. It was a remnant of a household register from 2142, missing a corner; he backed it with a sheet of repair paper as thin as the original, adjusting the edges bit by bit with the tweezers.

Only when he was done did he turn around.

"I'd guess the sixty-two counties you calculated didn't plot as a line."

"No."

"Not the kind that curves upward," Shang Shuo said. "There's a flat stretch."

"The first two hundred years were flat."

"The first two hundred years," Shang Shuo said. "Hmm."

He took Cheng Yan's graph paper and studied it for a long time. Cheng Yan sat opposite and waited. Outside the window, the bookbinder was sharpening a pair of scissors, the whetstone wetted, producing a dull sound.

"I'll give you a counterexample," Shang Shuo said.

"Not *Cuopai*?—"

"Not that one," Shang Shuo said. "This is earlier."

He went to the bookshelf, pulled out a hardbound volume, and spread it open. It was a manuscript copy of the *Gazetteer of the Three Prefectures of Mian, Yuan, and Heng*, on yellowed continuous-history paper.

"In 2170, the court pushed a system onto Mianzhou," Shang Shuo said. "Called the Six Departments. Personnel, Revenue, Rites, War, Justice, Works. Six departments per county, each with a chief clerk and several copyists beneath. That was the template."

"Still in use in 2190?"

"Still in use," Shang Shuo said. "Mianzhou used it, Yuanzhou adopted it, Hengzhou adopted it too. For two hundred and twenty years, the three prefectures used the same template."

"And the node counts?"

Shang Shuo pressed a finger to a page of the manuscript.

"Mianzhou had nineteen two hundred years ago," he said. "Now it has twenty."

"Yuanzhou nineteen, now twenty-one."

"Hengzhou eighteen, now nineteen," Shang Shuo said. "Over sixty years, each prefecture's population doubled or tripled. The number of people managing affairs did not decrease but increased—not people, but nodes."

Cheng Yan looked at the three numbers.

"Why," he said. "If the template is copied, things should be easier to substitute, and nodes should be fewer."

"Good question," Shang Shuo said. "Hmm. I investigated for twenty years and found only one thing: when a template is copied, nothing new is generated."

"Nothing new is generated?"

"You copy a set of departments to a second prefecture—what do you copy?" Shang Shuo said. "You copy the division of labor and document formats of the Six Departments. After copying, how local canals are built, how local taxes are set, how local lawsuits are conducted—the six departments still have to figure these out themselves. What they figure out is written in each prefecture's local regulations, not in the template."

"The template doesn't include these."

"The template doesn't include these," Shang Shuo said. "So copying generates no new nodes. When a third prefecture copies a second, it copies the same way. But the first prefecture was not copied—it grew over two hundred years, producing nineteen."

Cheng Yan said nothing. He pressed his finger to the flat stretch of the first two hundred years on his graph paper.

"So compounding is not copying," he said.

"Compounding is copying followed by alteration," Shang Shuo said. "Copying alone generates no interest."

He paused.

"Turn it around," he said. "Is there a reverse case in your sample?"

"Yes," Cheng Yan said. "The three prefectures."

"Right," Shang Shuo said. "The three prefectures generate no new nodes, yet their population tripled. Your g_K is zero for the three prefectures. Your g_K is not zero elsewhere."

"So g_K is not an attribute of the community."

"g_K is an attribute of the domain," Shang Shuo said. "Or rather, how much in that domain is 'both reusable and localizable.' The compounding law in your model holds for reusable domains—not communities, not population."

"So how should I write it?"

"Write it in," Shang Shuo said. "Don't take it out."

"I'm not taking it out," Cheng Yan said. "I'm limiting it."

"Limited to where?"

"Limited to the condition that compounding holds only in domains where knowledge is reusable," Cheng Yan said. "The three prefectures are a counterexample; write the counterexample into the main text."

Shang Shuo nodded. He picked up a note from the desk, wrote a few words, and handed it to Cheng Yan. It bore the names of the three prefectures and a sentence:

"Exceptions are history."

"Why write this?"

"Because your model is a rough figure," Shang Shuo said. "What a rough figure fears most is not someone attacking it with a counterexample, but someone explaining the counterexample away. If you write it in, it becomes part of the model; if you explain it away, you incur a debt, and debts must eventually be repaid."

He paused.

"I've seen debts repaid," he said. "Hmm."

"Who?"

"In 2172 I supervised a student," Shang Shuo said. "Surname Mo, more than twenty years your senior. He worked on prefecture-county land systems, did excellent work, a national model."

"What happened to him?"

"He had three counterexamples. All of the same type: a county where land prices had not risen in three hundred years, yet his model said they should rise, and they did." Shang Shuo said. "He explained them away. The first said the data were wrong, the second said the sample was special, the third said the period didn't apply. All three explanations were elegant."

"Then what?"

"Later he used that model to calculate salt administration, and the figure differed from the Ministry of Revenue by forty percent," Shang Shuo said. "The Ministry attacked him with counterexamples, and he parried with explanations, but couldn't hold out. He himself pulled out the three counterexamples again and admitted his model was flawed."

"Then what?"

"Then there was no then," Shang Shuo said. "He is sixty-eight, still sorting old archives at a county gazetteer office. The last time I saw him, he asked if I remembered a letter he sent me in the winter of 2172."

"What did the letter say?"

"In the letter he asked me whether those three explanations counted as explanations," Shang Shuo said. "I replied: they count, but only for the first time. Doing it a second and third time is just moving the debt from one place to another."

Shang Shuo pushed the note toward Cheng Yan.

"Write it into the model now," he said. "Then the debt is on the record."

——

June, Cheng Yan returned to the archives and reviewed the materials on the three prefectures again.

He needed to verify one thing: whether the template had really been copied verbatim.

He found Mianzhou's *Regulations of the Six Departments*, then Yuanzhou's *Regulations of the Six Departments*, and laid them side by side on the reading table. The Yuanzhou copy was a transcription, right down to the positions of the ruled lines and the copying errors—a blot on page eleven of volume three matched a blot on the Mianzhou original, though slightly offset.

He turned to Yuanzhou's local *Irrigation Regulations*. This was not a copy; Yuanzhou had written it themselves, adding a volume each year from 2173 to 2190, 117 volumes in all.

Cheng Yan went through them from the beginning. In volume thirty-one he came across an entry: in a certain year of major floods, three methods of levy were changed.

He stopped and recorded the year of that volume.

After that he copied forty-seven entries—Mianzhou's local regulations over two hundred years contained thirty-one similar entries; Yuanzhou's 117 volumes contained forty-seven.

He arranged the forty-seven entries by year, noting after each which department's daily operations the change involved.

The last entry was dated 2186. It concerned the Department of War.

He put down his pen and wrote a number on the paper: forty-seven entries, spread over 120 years, falling across four departments.

This was compounding. This was what the three prefectures had not generated: each entry was an act of localization, and each localization left a new irreplaceable judgment in some department's routine.

The three prefectures copied the template, so their population tripled while their node counts moved by only three.

Cheng Yan wrote in his research notes: In reusable domains, copying does not produce compounding; copying followed by localization produces compounding. The domain of the compounding law is therefore not the community, but the domain.

When he was done, he capped his pen.

——

July 14, Sublevel 2, the archives.

He returned to examine the final material for the last county: the case box of Mianzhou's River Patrol Office. The office had been abolished fifty-two years earlier; the box had been pulled from another container during later archival reorganization, its number misfiled among Mianzhou's various documents, out of place.

The staffing table was the top sheet in the box.

He had also retrieved that year's county seal register. The assignment list contained 204 items.

Cheng Yan laid the two side by side and checked them cell by cell.

When he finished, he wrote on the paper:

Yamen runners: eleven.

Assignments: 204.

His pen hovered over the paper.

Eleven people. 204 matters.

He classified the 204 matters by format. Fixed formats: 186. Blank formats requiring numbers or selections: 11. And seven that had to be reported upward, to be decided by the superior.

Eleven.

Eleven matters of judgment, eleven yamen runners.

Storeroom Administrator Wen made his rounds, stopped behind him, and glanced for a moment.

"Researcher Cheng."

"Hmm."

"How many times have you checked this staffing table?"

"Three times."

Wen said nothing. He took a small notebook from a nearby shelf, opened it, and handed it over.

The notebook contained Mianzhou's assignment directory, one page per year; the page for 2138 read: River Patrol Office, eleven, abolished.

"I entered that item three years ago," Wen said. "When I was compiling the directory, I glanced at it and thought it odd: so few people, so many matters."

"What did you think then?"

"I thought the office had broad jurisdiction," Wen said. "It had nothing to do with complexity."

Cheng Yan returned the notebook.

"Administrator Wen, you're right," he said. "It has nothing to do with complexity—I mistook 'broad' for 'complex.'"

Wen was taken aback.

"So what do you think now?"

"I now think that eleven is not eleven yamen runners," Cheng Yan said. "It is eleven matters that require someone to make a decision. Headcount is headcount; nodes are nodes. They look alike, but they are not the same."

Wen closed the notebook and thought for a moment.

"Then you'd better be careful," he said. "There are plenty of such cases in the archives. If you take headcount for nodes, all sixty-four counties are wrong."

"I know," Cheng Yan said. "That's why I checked for three years."

"You've been checking for three years; everyone in the archives knows," Wen said. "The day before yesterday, the storeroom director asked me whether the person on Sublevel 2 was counting heads. I said no, he was counting matters."

"What does he think?"

"He thinks you counted wrong," Wen said. "I said you didn't count wrong; you just counted too carefully."

——

The back of the staffing table was blank. Beneath the signature, in print half the size of the main text:

Abolished by imperial order in 2139.

Cheng Yan calculated on paper. In the year the River Patrol Office was abolished, its eleven yamen runners were distributed among four offices: River Works, Embankments, Transport, and Water Conservancy. One office split into four, and each of the four offices had its own judgment posts.

He retrieved the staffing tables for those four offices for that year. Their yamen runners totaled 39.

Before that, of the eleven runners' assignments, only 11 required judgment.

Cheng Yan wrote the figures in the margin: Abolish one office, add 30 nodes.

No one more; no county larger.

He sat with that sheet for a long time. The reading room lights dimmed another notch.

He struck out a half-written line in his notes. It had read: The effect of institutional change on complexity remains to be examined.

He crossed it out and wrote a new line:

The effect of institutional change on complexity cannot be treated as continuous growth.

——

[Paper · Volume 1 · Section 4] The Law of Complexity Growth

This paper presents the evolutionary form of complexity and delimits its domain of applicability. The term complexity as used herein, with its definition and operationalization given in Volume One, Section One, is the number of functionally irreplaceable nodes in a community.

**The Evolutionary Form.**

```
dC/dt = g_K · C − μ · C + Θ(t)
```

In plain terms: complexity grows by compounding—the small increment added each year becomes the foundation for a larger increment the next year; g_K is the rate of knowledge growth, μ is the rate at which the community actively relinquishes complexity, and Θ(t) is a non-locally-replicable technological leap. The solution of Equation (1) when μ = 0 is C(t) ≈ C₀ · e^(g_K · t). Throughout this volume μ is taken as zero: no one actively relinquishes complexity, which is the first known omission in this model.

**Magnitude of Knowledge Growth.** Based on the author's measurements, g_K ranges from 0.6% to 2.1% per year; the standard calibration adopted throughout this paper is 1.1%. This value was replaced once in the predictions of Volume One, Section Three, for the same reason given there.

**Delimitation of Applicability.** This paper acknowledges one counterexample. From 2170, the prefectures of Mian, Yuan, and Heng used the same administrative template for 220 years; their populations each doubled or tripled, while their irreplaceable node counts changed from 19, 19, 18 to 20, 21, 19. The author accordingly proposes: **Compounding occurs only in domains where knowledge is both reusable and localizable, not in domains where it is merely copied.** When the template is copied to a second prefecture, what is copied is the division of labor and document formats; the localizable elements—local water conservancy, local taxation, local litigation—are not in the template and must be worked out locally, with each localization leaving a new judgment in some department's routine. Over 220 years, the three prefectures' local regulations recorded 148 modifications, 117 of them in Yuanzhou, the rest scattered across Mianzhou and Hengzhou, not one entering the template.

**A Phenomenon This Paper Fails to Handle.** Across this paper's 64 counties, each with a three-year continuous sequence, complexity rises continuously in most counties but exhibits discontinuous jumps in several. These jumps occur synchronously with the abolition, merger, or division of administrative bodies: when an office is abolished, its judgment items are distributed among several other offices, and each office, acquiring new items, adds irreplaceable nodes. The author verified one case: before the office's abolition, 11 runners handled 204 assignments, of which 11 required human judgment, equal to the number of runners; after abolition, the judgment items were distributed among four offices, each adding irreplaceable nodes by taking on new items, a combined increase of 30, while population and total workforce remained unchanged.

Equation (1) in this paper cannot handle such jumps, because they are determined by institutional events, not by knowledge growth. The paper's treatment is to mark institutional abolition and merger events separately and not to count jumps in the growth in the predictions made herein. The paper acknowledges this treatment is crude: it deducts jumps from growth without specifying their timing or magnitude.

**A Corrected Intuition.** A long-popular view holds that the larger the population, the more complex the governance. The author found that he himself had defaulted to this view for 20 years in his measurements, but this paper's operational definition negates it: runner count is headcount; the number of judgment matters is the node count. The two may be equal, but need not be, and can differ widely. Taking headcount as complexity yields the wrong direction in almost every county.
