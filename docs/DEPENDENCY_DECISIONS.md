# Library/framework choices for this build

## Adopt now: Hypothesis

Hypothesis is added as a pinned test dependency and used in `backend/tests/test_security_properties.py` to exercise baseline route detection and rate/error thresholds across generated inputs. CI already installs `backend/requirements.txt` and runs pytest, so these checks run with the normal test suite. This adds useful edge-case coverage without adding a runtime dependency to the API behavior.

## Keep: FastAPI

The project already uses FastAPI, Pydantic validation, ASGI tests, and middleware. Replacing it with Django, Flask, Litestar, CherryPy, TurboGears, Quixote, Albatross, or Aquarium would create migration work without solving a demonstrated problem. Keep the current framework unless an explicit requirement (for example, Django's integrated admin/ORM) justifies a migration.

## Defer or do not adopt without a concrete feature

- **ML/optimization:** AIMA, PyDatalog, SimpleAI, GraphLab Create, Feature Forge, Orange, PyBrain, PyML, MIPy, Milk, SAMBO, scikit-learn, Shogun, MDP-Toolkit, LibSVM, Weka, Monte, SOM, scipy.optimize neural networks, neurolab, ffnet, FANN, bpnn.py, PyAnn, and Pyrenn do not currently address a specified, validated product requirement. In particular, do not introduce a model into health guidance without a documented dataset, clinical/safety validation, monitoring plan, and human oversight.
- **Text processing:** NLTK, Gensim, and Quepy are not currently needed for the existing API/retrieval implementation. Reconsider only when a specific corpus processing or entity/query parsing task is defined and evaluated.
- **Test frameworks:** nose2 and testify duplicate the current pytest workflow. Behave is useful if product acceptance criteria need business-readable BDD scenarios, but no such scenarios are defined yet. Robot Framework is aimed at end-to-end UI/robotic automation and would require a running deployment/browser test stack; defer until that is an explicit delivery need. Hypothesis complements pytest rather than replacing it.

## Adoption criteria

Before adding a library, identify the problem and acceptance test it solves; verify Python compatibility, maintenance/release health, license, dependency footprint, security advisories, and operational cost. Add it only when the benefit exceeds the new attack surface and maintenance burden.
