---
name: tweetclaw
description: Use the TweetClaw OpenClaw plugin for X/Twitter automation through Xquik. Activate for search tweets, search tweet replies, monitor tweets, follower export, user lookup, media upload, media download, webhooks, direct messages, giveaway draws, and reviewed post tweets or post tweet replies.
homepage: https://github.com/Xquik-dev/tweetclaw
---

# TweetClaw

TweetClaw is the OpenClaw plugin for structured X/Twitter automation through Xquik. Use it when an agent needs account-backed X/Twitter workflows with OpenClaw approval prompts rather than ad hoc browser selectors.

## Install

```bash
openclaw plugins install @xquik/tweetclaw
```

The npm package `@xquik/tweetclaw` is the install source. The [ClawHub listing](https://clawhub.ai/plugins/@xquik/tweetclaw) is useful for discovery and package review.

## Configure

```bash
export TWEETCLAW_XQUIK_AUTH="<your-key>"
openclaw config set plugins.entries.tweetclaw.config.apiKey "$TWEETCLAW_XQUIK_AUTH"
openclaw config set tools.alsoAllow '["explore", "tweetclaw"]'
```

## Use Cases

- Search tweets and search tweet replies for public product, launch, or support signals.
- Monitor tweets and deliver webhooks for agent follow-up workflows.
- Run follower export, user lookup, media upload, and media download tasks.
- Draft or post approved tweets, post tweet replies, direct messages, and giveaway draws.

Write-like actions should stay behind OpenClaw review and approval prompts.
