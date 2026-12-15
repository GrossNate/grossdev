+++
title = "Advent of Code 2026"
date = 2026-12-14
draft = false
description = "Thoughts on doing Advent of Code for the first time in the age of AI."

[extra]
status = "draft"
generate_social_card = true
+++

I've been aware of [Advent of Code](https://adventofcode.com) for quite a while,
but every year I wouldn't think about it until we were already a few days into
December. By chance, 2026 was the first time I happened to notice someone
talking about it on November 30, so I resolved that I'd give it a try. The tl;dr
is: it was fun and if you like writing code then I recommend it!

This was the first time in almost a year that I spent about a week writing code
with no AI assistance. Paradoxically, it's because an AI could have solved the
problems quickly that it made no sense to use AI. You either solve the problems
yourself or you're not going to get much out of it.

Writing code by hand, looking up documentation to figure out how to use
`.fold()` in Rust when you're used to `.reduce()` in JavaScript, adding in a
whole mess of `println!()`s when things just aren't turning out as expected -
these helped me achieve a flow state that I just don't get when I'm prompting an
AI to do things for me. I have an energy that's driven by wanting to solve a
problem rather than trying to figure out how to convince an AI to do what I
want. When I'm having trouble figuring out a problem myself I get frustrated,
and that frustration is relieved when I learn and make progress. When I'm having
trouble getting an AI to code what I want I get angry, and that anger doesn't
really go away when I finally express the task in a way the machine can
understand or (more often lately) when I outline a non-hacky approach to take.

I think my enjoyment of the experience was also linked to the fact that I used
it as an opportunity to get better at Rust. If I had used a language that I was
better at I think the easier challenges would have been too easy and the harder
challenges would not have been made any simpler.

All my code is available at <https://github.com/GrossNate/aoc2026>, but if you
want to see any of the part one solutions you might have to dig into the commit
history because I didn't make separate files for part twos. My thoughts on each
day are below. They're not profound and exist mostly because I'm trying to get
in the habit of writing more.

> [!WARNING]
>
> Spoilers ahead!

## Day 1

2 stars<br /> Conceptually very easy and not particularly interesting, but part
one took about three hours because I hadn't written anything in Rust in quite
some time. Part two was trivial.

## Day 2

2 stars<br /> Not much harder than day 1, but part two was slightly more
interesting. Still getting into the swing of things with Rust, so also took
about three hours.

## Day 3

2 stars<br /> Part one was pretty easy, but I struggled with part two. It
finally clicked when I expressed the relationship between the points
algebraically.

## Day 4

attempted, no stars yet<br /> I started out working on this at the airport and
then continued on the plane where the only thing I figured out was that the seat
pitch in domestic economy class on United is now too small to let me open my
laptop fully. I thought I had figured out an algorithm for part one, but
realized after implementing it that I hadn't covered all the possibilities. I
might come back to this sometime.

## Day 5

not attempted yet<br /> I haven't had a chance to try this yet, but part one
looks easy enough.

## Day 6

1 star<br /> Got part one pretty easily, but my method didn't help much for part
two. I've got an idea for a solution for part two but haven't been interested
enough to attempt it yet.

## Day 7

1 star<br /> Again, part one was pretty easy but my method was no good for part
two. This was the point where I decided that I'd just be okay with solving part
ones.

## Day 8

not attempted yet<br /> Haven't had a chance to work on this yet, but at first
glance part one doesn't seem bad.

## Day 9

1 star<br /> This was a fun one. I don't think part two is within my grasp
without doing some additional research.

## Day 10

not attempted<br /> Might be able to solve this one with recursion if it's small
enough, but I'm not sure and also it's not as interesting to me. I think if this
had come on day 4 I'd probably bang my head against it until I solved it, but
since I already broke my streak on day 4 I can let this go.

## Day 11

1 star<br /> Part one was pretty straightforward and because my Rust has
improved I think this was my fastest part one. Then I tried just writing a
simple "reversed" version for part two and quickly realized that I'd need
something more efficient for it to work. This was the first time I consulted AI
for anything other than simple Rust issues (the borrow checker is not yet my
friend). I was interested enough that I let AI coach me through a solution, but
I'm not taking a star for that part.

## Day 12

not attempted<br /> LOL I looked at this and I'm not even tempted to attempt it.
