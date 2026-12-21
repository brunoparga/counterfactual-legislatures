---
layout: essay
title: Open-list Proportional Representation in the USA
description: A way to implement nationwide list-based proportional representation for the US House. It uses a tiered model with multi-member districts, similar to Denmark's.
year: 2026
permalink: /list-pr-in-the-usa/
---

# Open-list Proportional Representation in the USA

This is an idea of how list-based PR could work in the USA. It is based on multi-tiered PR systems like Austria and especially Denmark. Areas of the plan that could be tweaked have footnotes.

## Size of the House and Apportionment

The number of House members is determined by the "Wyoming rule"; seats are apportioned such that the average district population is that of the smallest state. That "base number" is then doubled for each state [^1] to make the total size. [Details](/list-pr-in-the-usa/seats/)

## Districts

The "base number" of seats in each state is divided in districts of fixed nationwide size - 5 to 9 seats or 6 to 11 probably work fine. States with less seats than the minimum do not get any extra; the whole state is one district. In the nationwide step, each district will receive an additional number of seats equal to its "base number". The system aims to ensure that the shapes of districts do not give any party an advantage or disadvantage.

## Candidacies and Voting

Parties present unordered lists of candidates in each district, at most twice the "base number" [^2]. Parties define on a nationwide level how candidates are selected. Independents are allowed, treated as single-candidate parties. Each voter votes for one candidate [^3].

## Counting and Party Apportionment

Any candidates reaching a quota of votes - e.g. votes divided by seats - is elected, up to the base number for the district. Each district also totals the number of votes for each party. Those numbers are used to calculate a nationwide number of total seats for each party [^4], preserving the seats already allocated [^5].

## Filling Out All the Seats

All the candidates not yet elected are ranked by their vote share in their district [^6]. Sequentially, each candidate is elected if neither their party nor district has reached its full entitlement, and eliminated otherwise.

## Result

All votes nationwide count equally; parties get a proportional share of seats by construction, except that the system has a small bias towards local, possibly independent candidates winning seats directly in the first step.

## States Can Run Nationwide Elections

A possible objection is that nationwide proportional representation is impossible because elections are run by the states. There is already a counter-example: the National Popular Vote Interstate Compact[^7]. With the NPVIC, signatory states collect the result of the nationwide popular vote for President and cast their electoral votes for the winner, even if another candidate won in their own state. If state officials collecting data from all other states is one way the President can be elected by nationwide vote, it can also be used to elect Congress, assuming the enabling legislation for the present proposal does not establish a federal mechanism to allocate winners of the state-run elections.

## Notes

[^1]: An alternative would be to just run Sainte-Laguë or Huntington-Hill until the smallest state had two Representatives, but that might leave states with an odd number. That makes the overall math a bit less elegant and might give rise to perceptions of unfairness.

[^2]: Optionally, parties are limited to present twice as many candidates as the base number for a district.

[^3]: Unranked voting for multiple candidates could be implemented, either requiring all of them to be from the same party or not (panachage). This might make the math more complicated.

[^4]: At this step, a threshold such as 2% of votes might be implemented.

[^5]: One way to do this, which is possibly a bit over-complicated is: run the normal divisors method, but after the apportionment remove seats sequentially, starting from the lowest divisor, allocating it to independents and to candidates of parties that won more seats directly than their vote share would entitle them to. With a large number of seats allocated nationwide, this should be uncommon.

[^6]: Potentially multiplied by the size of the district and divided by the number of votes each voter is entitled to, to equalize across multiple districts.

[^7]: The NPVIC has been enacted into 18 states and DC, totaling 222 electoral votes; it will be applied to select Presidential electors once enacted by states with a total of at least 270. Its mechanism is clear enough to serve as a model for our proposal regardless of not yet being applied.