name: Feature request
about: Suggest an idea or improvement for the project
title: ""
labels: ["enhancement"]
assignees: ""

body:
  - type: markdown
    attributes:
      value: |
        Thank you for suggesting a feature or improvement.

  - type: textarea
    id: problem
    attributes:
      label: Problem or opportunity
      description: What problem are you trying to solve?
      placeholder: Describe the user problem or opportunity.
    validations:
      required: true

  - type: textarea
    id: proposal
    attributes:
      label: Proposed solution
      description: Explain the idea or solution.
    validations:
      required: true

  - type: textarea
    id: alternatives
    attributes:
      label: Alternatives considered
      description: What other approaches did you consider?
    validations:
      required: false

  - type: textarea
    id: impact
    attributes:
      label: Expected impact
      description: What value would this add for users or contributors?
    validations:
      required: false

  - type: textarea
    id: additional
    attributes:
      label: Additional context
      description: Add screenshots, references, or supporting notes.
    validations:
      required: false
