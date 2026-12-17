# Video Production QC Gate

Use this gate before producing a video and again for every rendered video, revision, style test or still frame before it is sent as a preview or described as ready. The channel or project SOP still supplies the style, script and schedule rules. This gate supplies the brief stated before spend and the evidence that the file in hand actually meets it, and where the two differ the stricter rule wins.

## Brief the video before spending on it

- State the video type in plain words before generating voice, writing a render job or handing over a prompt. Name the format, the exact hook line, the story beats, the target duration, the voice and language, and the palette.

- Say what the video is not when a format change could be misread. A new topic inside a locked format needs the brief in the same message, before any prompt. A new or changed format needs the user's choice on the type first, before voice or render spend.

- Compare the concept against the last two episodes of the series before production. A hook pattern may repeat, but the middle structure, twist and visual gimmick must differ, and renaming the setting or product does not count as different.

- Send a short voice sample after the brief and before the full render whenever the voice, language or accent is new or is the deciding quality against a reference. A voice known to be flat or accented for that language is a named gap to disclose, never a match to claim.

## Hand a delegated render over in one step

- Do every step your own tools can run yourself. Delegate only the step that needs the user's machine or another agent, and say plainly which step that is and why.

- Give the user one exact prompt to paste, with absolute paths to the instruction and job files, the expected output files, and the no-upload boundary inside the prompt itself.

- Verify the workspace the external agent will open actually contains those files before telling the user to paste. A prompt pointing at an empty or wrong folder fails before it starts, however correct its text is.

- Keep a backup copy of the prompt in a named file beside the job. Never rely on a clipboard transfer arriving, and never make the user hunt through several near-identical prompt versions.

- Watch the output folder yourself and run this gate on what lands there. The user's part stays at one paste or one double-click, and status comes from the files, not from asking the user.

## Inspect the actual frames before sending

- Extract a contact sheet from the rendered file itself with `muse.exec`, covering the first and last seconds, every scene change and close-up, subtitle or card moments that carry a punchline, number or new speaker, and each timestamp the user previously flagged plus half a second either side.

- Open the contact sheet and the full-size frames at the riskiest timestamps with `muse.read` and look at them yourself. A render finishing, a script reporting success or a delegated worker claiming QC passed is not inspection.

- Compare frames half a second apart inside one shot to confirm real motion. Characters, limbs, props or camera must visibly move or change pose, with limbs attached, scale steady and no teleporting inside the shot.

- Compare the result side by side with the approved reference, still frame or previous approved version whenever equivalence is claimed or the engine, art style or footage source changed. Name every visible difference in plain words instead of presenting a near miss as a match.

- Hold a new engine or art style at a single full-size still frame or a short sample covering the hook and the hardest shot until the user approves that look. Render the full episode only after that gate passes.

## Check what frame audits keep catching

- Read every on-screen text layer as the viewer sees it. Speaker labels never print, spoken phonetic spellings never replace the correct written word or abbreviation, and punchline text never appears before the voiceover says it.

- Check text placement on the frame, not in the layout code. Nothing overlaps a stamp, card, face or platform buttons, text stays inside the safe area, and a thumbnail never repeats the same number or word in two elements or splits a number from its unit across lines.

- Check framing and scale on every contact sheet frame. Heads and bodies cropped by the edge, a foreground character covering the main character, signs or number boards, cropped sign text, and a tiny character lost in an empty frame all fail the gate.

- Check the palette against the brief on the frames themselves. A bright brief never ships dark or murky, and a night or horror brief keeps readable film colour instead of crushed pure black.

- Check continuity and story logic across cuts. Lighting state, lit or unlit props, character presence before an entrance, and any screen inside the scene must match the main scene at that second.

- Check for leftover artefacts at full size. Blur or pixelated patches, misplaced overlays on faces, floating props, black edge lines and cheap abstract clips standing in for real scenes all fail the gate.

- Probe the delivered file with `muse.exec` before sending. Confirm duration, resolution, frame rate, audio sample rate and channels, loudness and that the ending completes with its tail intact instead of cutting mid-word or mid-action.

## Fix, then re-check the same evidence

- Fix only the defects the user named on a revision and preserve every approved scene, voice and subtitle outside that range. Re-extract the flagged timestamps and their neighbours after the fix and confirm the untouched range still looks as approved.

- Treat a defect your own QC finds the same way. Fix it and re-check before sending rather than shipping it as a minor note, unless the user has already said that class of small defect is acceptable.

- Send a light preview the user can open on a phone alongside the master file, and verify the light file size, codec and duration before attaching it. A preview the user cannot open has not been delivered.

## Report only what the evidence supports

- State which timestamps and frames you inspected, which defects you found and fixed, and what you did not verify, such as audio you measured but did not hear or motion between sampled frames.

- Never claim a render is equivalent to a reference, fully clean or ready to publish beyond what the inspected frames and probe results show. When it falls short of the reference, say so plainly, name the gap and offer the next step instead of asking for approval of a known miss.

- Keep the approval decision with the user. Passing this gate means the preview is honest and inspectable, not that it may be uploaded, scheduled or shared without the approval the project SOP requires.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](<skill-custom-connector-setup>), or build a custom connector.

## Alternatives for better results

- Keep the contact sheet with the project files beside the master, so the next revision can re-check the exact same timestamps and prove what changed.
