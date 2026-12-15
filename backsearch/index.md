---
layout: default
title: "FutureSim as a search benchmark"
description: "Comparing back-dated search providers on FutureSim."
nav: futuresim-backsearch
stylesheet: /assets/backsearch.css
image: /assets/images/backsearch/social-preview.png
permalink: /backsearch/
---

<section class="blog-hero">
  <div class="container">
    <h1 class="title">FutureSim as a search benchmark</h1>
    <p class="authors"><time datetime="2026-12-15">December 15, 2026</time></p>
  </div>
</section>

<article class="blog-content backsearch-article" markdown="1">
<div class="container" markdown="1">

We believe back-dated search with time cutoffs will be fundamental infrastructure for LLM training and forecasting. We are excited to see many companies release back-search tools over the last month. Today we are releasing results comparing the back-search tools from [Epochal](https://epochal.com/time-portal), [Exa](https://exa.ai/blog/exa-snapshot), and [Perplexity](https://www.perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine) on [FutureSim]({{ '/futuresim/' | relative_url }}).

<div class="backsearch-scores" data-backsearch-switch>
<div class="futuresim-leaderboard-tabs" role="group" aria-label="Forecast score">
<button type="button" data-backsearch-show="brier" aria-pressed="true">Brier skill</button>
<button type="button" data-backsearch-show="accuracy" aria-pressed="false">Accuracy</button>
</div>
<div data-backsearch-panel="accuracy" hidden>
{% include backsearch-chart.html chart="accuracy" %}
</div>
<div data-backsearch-panel="brier">
{% include backsearch-chart.html chart="brier" %}
</div>
</div>

## Background

<i>Backtests</i>, which evaluate models on events that have already occurred but are beyond their “knowledge cutoff”, are fundamental to the science and development of forecasting systems. They allow evaluations without having to wait months for live forecasts to resolve. A crucial challenge is that no part of the system should <i>leak</i> information beyond a time cutoff <i>T</i>, which can depend on the question and forecast horizon being tested. In the past, we could not use any standard search API’s, like Google, Exa, etc. because of leakage<i>. </i>

Leakage can compromise evaluations by making forecasting easier than it should be, sometimes turning it into a mere search task. For the OpenForecaster project, we had to use our own local back-search setup, which we built on top of reliably time-stamped offline snapshots from CommonCrawl News, and LanceDB hybrid retrieval. Maintaining this over the last two years was a major painpoint for us and those building on top of our work as local search systems can be hard to setup, require a large amount of storage, and can break guarantees on reproducibility.

<img class="backsearch-diagram" src="{{ '/assets/images/backsearch/futuresim-environment.png' | relative_url }}" alt="Diagram of how FutureSim replays news and collects forecasts over time." width="2104" height="1784" loading="lazy" decoding="async">

Back-tests were particularly challenging for [FutureSim](https://openforecaster.github.io/futuresim/), a benchmark we released in May 2026. FutureSim evaluates how good frontier agents are at updating their world model as new information arrives in the real-world over many months. In FutureSim, we simulate how models would have gotten access to new information every day as it happened in the real world, and allow them to decide which predictions to update. This makes FutureSim a strong, realistic test for LLM continual learning over time, which requires open-ended agentic reasoning to seek information and make bayesian updates. In some of our runs, a single agent makes as many as 15,000 tool calls, launching 100s of subagents and spending over 5M tokens.

## FutureSim as a Search Benchmark

Until recently, we’ve used FutureSim as a benchmark for frontier models in their native harnesses with our own back-search setup. With the recent releases of multiple API’s that offer back-dated search as a service, we are excited to use FutureSim as a way to compare different back-dated search offerings. With FutureSim, we can evaluate both the coverage of the back-search tools proxied by how well agents perform on the overall forecasting task and also if they are prone to leakage.

We use our latest 2026 Q3 evaluation, which tests agents on predicting important events that happened between July to September 2026. We use the best performing models from our last release: Gemini 4 Neon, Carbon and Opus 5.5, at xhigh/high/max reasoning effort respectively, in their native harness. We replace their web search tool, disable internet access in the sandbox, and only provide access to the back-search tools from different providers in each run.

The best performing run is Gemini 4 Carbon with Epochal, on both accuracy and brier score. For the same model, Epochal outperforms Exa and Perplexity by 3-5 accuracy points. Gemini models performed strictly better with Epochal, while Opus 5.5 performed similarly with Perplexity and Epochal.

<section class="futuresim-q2-results backsearch-trajectories" data-futuresim-q2-results data-futuresim-provider-comparison aria-labelledby="backsearch-trajectories-heading">
  <h3 id="backsearch-trajectories-heading">Forecast scores over time</h3>
  <div class="futuresim-q2-heading">
    <div class="futuresim-leaderboard-tabs" role="group" aria-label="Forecasting model">
      <button type="button" data-futuresim-period="carbon" aria-pressed="true"
              data-src="{{ '/backsearch/data/gemini-4-carbon.json' | relative_url }}?v={{ site.time | date: '%s' }}"><img class="backsearch-logo" src="{{ '/assets/logos/gemini.svg' | relative_url }}" alt="" width="18" height="18">Gemini 4 Carbon</button>
      <button type="button" data-futuresim-period="neon" aria-pressed="false"
              data-src="{{ '/backsearch/data/gemini-4-neon.json' | relative_url }}?v={{ site.time | date: '%s' }}"><img class="backsearch-logo" src="{{ '/assets/logos/gemini.svg' | relative_url }}" alt="" width="18" height="18">Gemini 4 Neon</button>
      <button type="button" data-futuresim-period="opus" aria-pressed="false"
              data-src="{{ '/backsearch/data/opus-5.5.json' | relative_url }}?v={{ site.time | date: '%s' }}"><img class="backsearch-logo" src="{{ '/assets/logos/anthropic.svg' | relative_url }}" alt="" width="18" height="18">Opus 5.5</button>
    </div>
    <div class="futuresim-leaderboard-tabs" role="group" aria-label="Forecast score">
      <button type="button" data-futuresim-metric="brier" aria-pressed="true">Brier skill</button>
      <button type="button" data-futuresim-metric="top1" aria-pressed="false">Accuracy</button>
    </div>
  </div>
  <div class="futuresim-chart" data-futuresim-chart data-logos="{{ '/assets/logos/' | relative_url }}"></div>
</section>

Qualitatively, we find Epochal gave the agents the most useful evidence per search. Specifically, Exa and Perplexity rank first and filter afterwards, often coming back empty. We noticed that only Epochal searches inside the date window requested by agents (<code>from_date</code> to <code>to_date</code>). With Exa's Snapshot mode on, its start-date filter is ignored and Perplexity does not apply its from\_date filter in Time Machine mode. As a result, Exa was worse when agents asked about recent news.

At FutureSim’s daily cadence, we found no leakage that affected any question, across all providers. We perform leakage checks with Opus 5.5 and GPT 6.3 Astra given their native search tools. We specifically prompt them to find the earliest actual date each search result became available, and flag when the date they find is after the result that was returned by any of the providers during the FutureSim run. This methodology is sufficient to flag leakage in clearly leaky tools like Google Search, but might not be enough for narrower cases in the new back-dated search providers. For example, Epochal provides guarantees at a minute level, but FutureSim does not test that level of granularity. We are also looking into stronger ways to audit leakage for future versions.

## More Comparative Analysis

Aggregate results on model based benchmarks can hide differences, as models can often compensate for weaknesses of the tools they are provided. We now analyze the results returned by search providers across different axes like coverage, recency and relevance.

### Coverage

<div class="backsearch-table" role="region" aria-label="Share of results by source and provider" tabindex="0" markdown="1">

| Share of results | Epochal | Exa | Perplexity |
| --- | --- | --- | --- |
| Wikipedia | 2.6% | 3.2% | 0.1% |
| Yahoo (all sections) | 4.9% | 0.4% | 4.0% |
| Government (.gov) sites | 1.8% | 1.6% | 2.6% |
| Live-score sites | 0.2% | 0.6% | 1.0% |
| YouTube | 0.6% | &lt;0.1% | 0.0% |
| Facebook or Instagram | 0.5% | 0.0% | 0.0% |
| Reddit | 0.2% | 0.0% | 0.1% |
| X (Twitter) | 0.0% | 0.0% | 0.1% |

</div>

We find Epochal is the only provider that regularly returns results from social media and YouTube. With the same model, an Epochal run gave its agent 1.4 to 5.9 times as much snippet text as an Exa or Perplexity run.

We find Perplexity has the most international mix of sites. Most of Perplexity's extra breadth comes from regional news sites, and it has the highest non-English coverage. Alongside major news outlets, Exa's most-used sites include Wikipedia and specialist sports sites. Interestingly, Perplexity almost never returns Wikipedia.

We find that Perplexity particularly has a propensity to include duplicate results, i.e. separate results with the same facts. Epochal has the highest uniqueness among the returned 5 results.

<div class="backsearch-pair backsearch-pair--coverage" markdown="1">

{% include backsearch-chart.html chart="duplicates" %}

<div class="backsearch-table" role="region" aria-label="Search volume by provider" tabindex="0" markdown="1">

| Metric | Epochal | Exa | Perplexity |
| --- | --- | --- | --- |
| Mean distinct results per query | 7.27 | 3.50 | 3.66 |
| Mean snippet words returned per query | 2,335 | 1,150 | 683 |
| Mean queries per run, overall | <b>1,523</b> | <b>1,804</b> | <b>2,126</b> |

</div>

</div>

Overall, Epochal provides the most distinct search hits per query, and the most words as well. We hypothesise this leads to its improved accuracy and models having to make fewer API calls.

### Recency

{% include backsearch-chart.html chart="recency" %}

As a proxy for which back-search provider surfaces more up to date news given the <code>to_date</code> constraint, we check how often results from the <code>to_date</code> are included. We find Epochal surfaces the same date’s results more often than Perplexity, with Exa lagging behind significantly.

### Relevance

{% include backsearch-chart.html chart="relevance" %}

We use GPT-6 Luna to judge the relevance of each search result returned by the providers for the given question. For each provider, we limit to search queries where it returns ≥ 5 results, take the top 5 results for each query, and then compute the % of results GPT-6 Luna marks as relevant. Note that the set of ≥ 5 result queries is different for each provider, and smaller for Exa and Perplexity, which might lead to selection effects. We find that Perplexity and Exa outperform Epochal on this metric.

## Conclusion

We find the new back-dated search tools from all providers quite compelling. Clearly, we are beyond the days where we had to rely on our local search system (special thanks to all providers for granting us credits for benchmarking!). Overall, currently we think Epochal clearly stands out as the best choice. It never came back empty, and gave agents the latest and most useful evidence. Perplexity has a strong regional language coverage, while Exa is strong on sports-coverage.

Overall, we anticipate back-dated search will be increasingly important for LLM training and system development going forward, as it allows replaying historical contexts for open-ended decision making. FutureSim can be a valuable benchmark for developers and researchers choosing between search API offerings, beyond just models.

---

</div>
</article>

<script src="{{ '/assets/backsearch.js' | relative_url }}?v={{ site.time | date: '%s' }}" defer></script>
<script src="{{ '/assets/futuresim-leaderboard.js' | relative_url }}?v={{ site.time | date: '%s' }}" defer></script>
