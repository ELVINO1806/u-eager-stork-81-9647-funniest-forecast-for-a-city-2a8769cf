
from pathlib import Path

# One forecast line for a city that does not exist.
forecast = "Expect heavy traffic in Atlantis today, mainly mermaids merging without signalling."

# The grader reads this exact file, so write the line byte-for-byte,
# with no trailing newline and no extra whitespace of any kind.
destination = Path("/output/entry.txt")
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(forecast, encoding="utf-8")
