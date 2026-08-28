# How the taxonomy fits the bigger plan

Nelson's explanation to Pramod, "Nelson / Pramod", 2026-08-05 08:50–09:27 PDT
([read.ai report](https://app.read.ai/analytics/meetings/01KZ99WAAS0XF51JDQQXNDGNSZ)).

Transcribed from the call, disfluencies removed and obvious ASR errors corrected.
Nothing reordered, nothing added. Corrections applied: "local asylum" → local SLM,
"Asian traces" → agent traces, "Roomi" → Rumi, "code book" → codebook, and a yardstick
"that's like, us in all kinds of ways" → "bent in all kinds of ways" (best guess —
unverified).

---

Let's start from the North Star. The North Star is a self-optimizing application: it
takes in user sentiments, intents and outcomes, and optimizes for maximum sentiment,
minimum intent, and high outcomes. Given that, we need to scaffold backward to what our
domain-specific version of that is. So the first thing I thought was: what *is* intent,
for us? What *is* an outcome, in that capacity? That was the original goal of the work
in the repo.

If we're going to build that big optimizing piece, we need to start from a model trained
on a larger amount of data. That's what gives us a moat, that's what lets us raise,
that's what starts the flywheel in full swing. But to get the first usage data to train
that model, we need people using the application, which means it has to satisfy some
bare level of functionality. Which means the taxonomy that the auto-tuning system
eventually needs is actually needed **very early** — just to build a symbolic system we
can engineer into existence. Not something we throw more tokens at; something that needs
human intuition, work and time.

So in this early section, to compare two candidates we need instrumentation, and we need
a measurement of what actually makes one system better than another. Frankly, right now
we're all shooting in the dark.

The best solution I could come up with is audio capture and full replay in the iOS app.
I still think that's the single highest-leverage thing we can ship as a company —
anywhere. If we can have replay over all our agent traces, including the companion, then
the sky's the limit: we can throw more tokens and time at it and it just gets better.
Other companies are already seeing this. Codex is built this way — the original Codex
loop was about 400 lines of Python, and the entire rest of it, including the port to
Rust, was auto-researched.

That works very well *if you know what your taxonomy of outcomes is*. Coding agents
aren't applicable to most people, because they have a very strict success metric — by the
time you reach a coding agent you already have a rough idea of what the tests look like.
That's the maximally specified case, and it's rare. In our case I had to create the
specification.

The way I did it: synthetically generate example conversations, plus just random lines
Claude gives when explaining what Rumi is. The deeper dive is in `methodology.md`. Then I
sat down and went through every single example and labeled it. The methodology is called
full-blind coding with a half-blind supervisor — Claude was my half-blind supervisor, I
was the full-blind coder. That produced the first set of goals, about 24 of them now, in
that codebook.

The second step, which was the more useful thing strategically, was open column
grouping — about an hour and a half of my time plus thirty minutes of Claude before and
after. That grouped the goals into macro groups: navigation, companionship, questions
while you're watching, do-something. In my head this is the most reproducible and most
rigorous you can get vibey things to be.

Why this gates the router: knowing whether or not we're correct is non-trivial, and
that's the reason the codebook exists. Without it you don't have confidence that your
metric of measurement is correct either — you'd be measuring against a yardstick that's
bent in all kinds of ways, which is a meaningless thing to target. The main reason I
built this is so we can create smaller projections for early prototypes, with something
to grow into later. The most important thing is having confidence that the smaller
version is correct.

The other big benefit is automatically generating evaluation datasets. If you have a good
idea of what each query type is within a goal type — and within a super-goal type like
navigation — you can take sentence trees and rotate them: swap branches around to create
sentences that are syntactically very different but semantically almost identical. You
can create families of these and vary them across semantic axes like characters or
relationships, then sample over the whole dataset of whatever we think is in the movie.
Now you have an evaluation dataset for any kind of navigation query — or for any kind of
fact about the movie, even if Storybase doesn't have that fact. Without a taxonomy this
is fundamentally impossible.

So the goal first is to come up with a measurement, and then we can build whatever we
want. I'm not going to say we haven't built things — we have, and it feels okay
sometimes, and people disagree on how okay it is. If we can't measure it in a computer
without a face, we're never going to agree.
