# cosine-similarity

Compute the cosine similarity between two vectors in pure Python (no dependencies).

## Requirements

- Python >= 3.13
- [uv](https://docs.astral.sh/uv/)

## Run

```bash
uv run cosine_similarity
```

Or without the script entry point:

```bash
uv run python -m cosine_similarity.main
```

## Usage as a library

```python
from cosine_similarity.main import cosine_similarity

print(cosine_similarity([1, 2, 3], [2, 3, 4]))  # 0.9926
```

Raises `ValueError` if the vectors differ in length or either has zero magnitude.
