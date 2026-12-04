# Rendering validation

This fixture is built by `scripts/check_rendering.py`. It is not listed in the publication manifest and is not part of the published site.

## Mathematics

Inline mathematics: $E = mc^2$ and a relation $a^2 + b^2 = c^2$.

Display mathematics:

$$
\int_0^1 x^2 \, dx = \frac{1}{3}
$$

## Table

| Quantity | Symbol | Value |
|---|---|---|
| Speed of light | $c$ | $3 \times 10^8$ m/s |

## Code

```python
def square(x: int) -> int:
    return x * x
```

## Diagram

```mermaid
flowchart LR
  A[Input] --> B[Process]
  B --> C[Output]
```

## Footnote

A statement with a footnote.[^1]

[^1]: The footnote text.
