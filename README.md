# Last Stop Market — Partner Design

Start with the [illustrated real-time guide](https://tomashusivarga.github.io/last-stop-market-design/#plan) and [current rules](design/REALTIME_RIVER.md). The previous operation tables, saves and reports are historical references.

This public repository is the shared partner reference for the current Last Stop Market design. The [website](https://tomashusivarga.github.io/last-stop-market-design/) is the quick walkthrough; the `design/` folder contains its linked design documents, structured content and supporting validation material.

The detailed source files are mirrored from the project's `GameSheet` folder. Raw market research records, unrelated asset-automation files, credentials, local caches and Unity project files are intentionally excluded. Links to those research records point to the research note in `design/PUBLIC_RESEARCH_REFERENCES.md`.

After a design change is accepted in the project source, refresh this mirror from the current `GameSheet` folder:

```powershell
py tools/sync_from_gamesheet.py 'D:\path\to\GameSheet'
```

Review the changed files, then commit and push them to `main`; GitHub Pages republishes the site from that branch. Keep changes made here in sync with the project source before treating them as approved design decisions. Partner suggestions can be submitted as issues or pull requests. Direct write access requires adding a GitHub collaborator.
