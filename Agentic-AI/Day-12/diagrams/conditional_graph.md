# Conditional Workflow

```mermaid
---
config:
  flowchart:
    curve: linear
---
graph TD;
	__start__([<p>__start__</p>]):::first
	retrieve(retrieve)
	classify(classify)
	urgent_handler(urgent_handler)
	normal_handler(normal_handler)
	later_handler(later_handler)
	__end__([<p>__end__</p>]):::last
	__start__ --> retrieve;
	classify -. &nbsp;later&nbsp; .-> later_handler;
	classify -. &nbsp;normal&nbsp; .-> normal_handler;
	classify -. &nbsp;urgent&nbsp; .-> urgent_handler;
	retrieve --> classify;
	later_handler --> __end__;
	normal_handler --> __end__;
	urgent_handler --> __end__;
	classDef default fill:#f2f0ff,line-height:1.2
	classDef first fill-opacity:0
	classDef last fill:#bfb6fc

```
