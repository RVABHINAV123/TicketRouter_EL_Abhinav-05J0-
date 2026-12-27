# TicketRouter public lab

[Model release](https://github.com/RVABHINAV123/TicketRouter_EL_Abhinav-05J0-/releases/tag/model-v1.0.0) · [Monitoring dashboard](https://rvabhinav123.github.io/TicketRouter_EL_Abhinav-05J0-/) · [Deployment configuration](../render.yaml)

## Demo

Use fictional tickets only. The customer workspace submits tickets, and the manager workspace shows counts, queue assignments and confidence. Public demo mode substitutes a fixed fictional contact and seeds 24 examples whenever the SQLite database is empty. Ticket text is visible to visitors. The demo database is ephemeral on the free web instance.

The static frontend gets its API origin at build time. If Render assigns a different frontend hostname, set TICKETROUTER_CORS_ORIGINS to the exact HTTPS origin without a trailing slash. Check /health for model_loaded and /docs for the interactive API.

## CI investigation

[The first Docker job](https://github.com/RVABHINAV123/TicketRouter_EL_Abhinav-05J0-/actions/runs/52111264814) stopped before the build. The fork had no model release. The fix was to publish the three inference files as ticketrouter-model-v1.zip on model-v1.0.0 and verify the archive checksum before extraction. The Docker image also uses a lowercase registry path with the trailing hyphen removed.

[The subsequent image test](https://github.com/RVABHINAV123/TicketRouter_EL_Abhinav-05J0-/actions/runs/52114319743) encountered a connection reset during startup. The readiness probe retries transient connection errors for a bounded time before checking model_loaded and real ticket predictions.

## Monitoring

GitHub Actions runs Evidently at 02:30 UTC daily and on manual dispatch. Set the GitHub repository variable TICKETROUTER_API_URL to the deployed HTTPS endpoint ending in /api/tickets. Without that variable, the workflow boots an isolated API from the same model release and identifies the data source on the report. If the configured public API fails, the workflow fails explicitly.

The [first run](https://github.com/RVABHINAV123/TicketRouter_EL_Abhinav-05J0-/actions/runs/52114348443) compared 24 synthetic tickets with a 17,026-row reference. Text length, word count and predicted queue all differed. The sample is small and deliberately synthetic. Assessing changes in accuracy would require verified labels. The published report contains aggregate features only.
