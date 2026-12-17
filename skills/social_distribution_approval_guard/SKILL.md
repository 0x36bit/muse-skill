# Social Distribution Approval Guard

This file amends Social Publishing. Read it with that skill whenever the work is sharing, reposting or distributing a post that is already live, or whenever a short reply might be the approval for doing so. The base skill still supplies everything else.

## Treat distribution as a fresh publish

- Treat sharing an already live post to each group, story, feed or other destination as publishing to a new destination. It needs the same exact approval as the original post, naming the post and every destination set.

- Do not carry approval across actions. Approval to publish the original post, a standing distribution routine for future posts, or an earlier share of a previous version does not authorize a re-share, a new link or a new destination set the user has not named.

- Name the exact post or link, the destinations and their count, the caption that will travel with it and the timing in the confirmation the user answers. Start no part of the distribution while that confirmation is pending, including through scheduled or delegated work.

## Anchor a short reply before acting on it

- List the questions currently waiting for the user's answer across the open threads before attaching a short reply to any of them. A reply that quotes or names its topic is anchored. A bare word or number is not.

- Never treat an unanchored short reply as approval for an outward action when more than one question is open. Words such as "bebas", "terserah", "ya", "lanjut" or "1" delegate or confirm only inside the question they answer, and an unidentified question delegates nothing.

- Ask one anchored question instead, naming the thread and the action in full, such as which post would be shared to how many groups and whether to go ahead. Label each pending question by its topic when you ask, so the next short reply has only one place to land.

- Accept a delegating reply as a decision only when it is anchored to the distribution question itself. Even then, send a message naming the choice you are making and the destinations before any destination is touched, so a misread surfaces while stopping is still free.

## Recover from a misread

- Stop the distribution at once when the user says the reply meant something else. Do not finish the remaining destinations and do not delete anything already sent without a fresh explicit choice.

- Verify the actual state destination by destination, live, pending approval or not sent, and report the exact counts. An interrupted share has an unknown state until you check it, never a guessed one.

- Offer the remaining choice plainly, complete the rest or leave what is live as it is, and wait for the answer without re-asking on a schedule. Silence is neither choice.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Page posts and Reels, Group posts and shares, and reading back which destinations received a post.

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for publishing and sharing posts, reels and stories.

- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for publishing and reposting to Threads.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](<skill-custom-connector-setup>), or build a custom connector.

## Alternatives for better results

- Present the distribution choice as tappable options naming the post and destinations when the channel supports it, so approval arrives attached to the action instead of as a bare word.
