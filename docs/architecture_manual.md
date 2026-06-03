# DFC Tool Technical Specification Manual

## 1. Mathematical Model (Shannon Entropy Mapping)
The runtime selector executes quick block samples to establish data density indices:
$$H(X) = -\sum_{i=1}^{n} P(x_i) \log_2 P(x_i)$$

Where $P(x_i)$ defines the statistical distribution probability of an individual byte chunk within the array segment stream. High entropy flags shift the engine execution route automatically away from standard structural codecs.

## 2. Integrity Bound Matrix Controls
Every tracking transaction documents verification metadata fields strictly within standard `.dfc.json` schema layers to prevent dynamic stream corruption or zip-slip system injection vulnerabilities.