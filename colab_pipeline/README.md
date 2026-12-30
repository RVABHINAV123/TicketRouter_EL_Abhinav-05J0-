# Colab ticket-routing pipeline

This isolated pipeline uses 600 synthetic ticket examples for a smoke test, not production data.

From the repository root:
  pip install -r colab_pipeline/requirements.txt
  dvc repro -f colab_pipeline/dvc.yaml

The processed data and model are DVC outputs and are not included in Git. Reproduce them from the synthetic raw CSV; no DVC remote was configured for this run.
