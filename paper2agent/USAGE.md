# Rivas Lab Paper2Agent Hub (All 5 Agentic AI Websites)

One zero-dependency **Model Context Protocol (MCP)** server connecting Claude Code, Claude Desktop, Cursor, Gemini CLI, Windsurf, or Antigravity to all five interactive research portals on [marivascruz.github.io](https://marivascruz.github.io/#paper2agent).

## One-Line Claude Code Install (All 5 Papers)
```bash
mkdir -p ~/.rivas-paper2agent && curl -fsSL https://raw.githubusercontent.com/marivascruz/marivascruz.github.io/master/paper2agent/rivas_lab_mcp.py -o ~/.rivas-paper2agent/rivas_lab_mcp.py && claude mcp add rivas-lab-paper2agent --scope user -- python3 ~/.rivas-paper2agent/rivas_lab_mcp.py
```

## Individual Paper2Agent Servers
| Site | Paper2Agent Server | Tools | Metadata Endpoint |
| :--- | :--- | :---: | :--- |
| [spatial-metaregression](https://marivascruz.github.io/spatial-metaregression/) | `spatial-metaregression-paper2agent` | 7 | `https://marivascruz.github.io/spatial-metaregression/paper2agent/metadata.json` |
| [bayesian-betabinom-metaregression](https://marivascruz.github.io/bayesian-betabinom-metaregression/) | `bbmr-ibd-epi25-paper2agent` | 6 | `https://marivascruz.github.io/bayesian-betabinom-metaregression/paper2agent/metadata.json` |
| [height-bayesian-metaregression](https://marivascruz.github.io/height-bayesian-metaregression/) | `height-bgmr-paper2agent` | 6 | `https://marivascruz.github.io/height-bayesian-metaregression/paper2agent/metadata.json` |
| [bipex-bayesian-metaregression](https://marivascruz.github.io/bipex-bayesian-metaregression/) | `bipex-bipolar-bbmr-paper2agent` | 6 | `https://marivascruz.github.io/bipex-bayesian-metaregression/paper2agent/metadata.json` |
| [polygenic-risk-atlas](https://marivascruz.github.io/polygenic-risk-atlas/) | `polygenic-risk-atlas-paper2agent` | 6 | `https://marivascruz.github.io/polygenic-risk-atlas/paper2agent/metadata.json` |
