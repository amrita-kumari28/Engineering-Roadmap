# Cyclic Workflow

```mermaid
---
config:
  flowchart:
    curve: linear
---
graph TD;
	__start__([<p>__start__</p>]):::first
	decide(decide)
	execute(execute)
	__end__([<p>__end__</p>]):::last
	__start__ --> decide;
	decide -. &nbsp;stop&nbsp; .-> __end__;
	decide -. &nbsp;continue&nbsp; .-> execute;
	execute --> decide;
	classDef default fill:#f2f0ff,line-height:1.2
	classDef first fill-opacity:0
	classDef last fill:#bfb6fc

```
