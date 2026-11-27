# Evaluation: EvoMap/awesome-agent-swarm (2026-11-15)
List: https://github.com/EvoMap/awesome-agent-swarm. READMEs read via tools/fanout.py map (quotes code-verified).

## Adopted (tools/swarm.py project_research, backup swarm.py.bak-aas, test line swarm-project-subq-urlgate)
- Hierarchical planning (DeepResearchAgent, https://github.com/SkyworkAI/DeepResearchAgent; desplega lead->worker delegation, https://github.com/desplega-ai/agent-swarm): each STATUS.md "Not done yet" topic is split once by a free model into 3 sub-queries (cached lab/_project/swarm/subq.json); rounds rotate topic, sub1..sub3. Smoke test returned a sensible sub-query. Not measured over time: check docs/research/SWARM.md yield per round.
- Verification gate (Sno Station "author does not get the last word", https://github.com/sno-ai/sno-station; LightAgent "verification-gated artifacts", https://github.com/wanxingai/LightAgent): project findings with no source URL are dropped, not filed. Cheap, deterministic, no model call.

## Rejected / already covered
- Sno Station agent-to-agent failover at 2% quota: needs its own runtime/sessions; our equivalent already exists (pace gate + agy-lane + free-model lanes). Handing paused Claude work to free models stays manual via tasks-agy/.
- desplega Docker-isolated workers over MCP: new service, no Docker benefit for our lanes.
- LightAgent checkpointed DAGs/restart recovery: runner.py already has lane claims + orphan-claim recovery; framework adoption = new dependency.
- AFlow MCTS workflow search (https://arxiv.org/abs/2410.10762): needs a benchmark/eval set per task; we have none for research. swarm_roles.py epsilon-greedy A/B already covers the cheap part.
- Idea noted, not built: Sno stall detection (kill run with no output for 15 min) for lanes; check runner.py has a similar stall guard before adding.
