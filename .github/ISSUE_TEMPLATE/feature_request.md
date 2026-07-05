name: Feature Request
description: Suggest a new feature
title: "[Feature] "
labels: ["enhancement"]

body:
  - type: markdown
    attributes:
      value: |
        Thanks for suggesting a feature! Please fill out the form below.

  - type: textarea
    id: problem
    attributes:
      label: Problem Statement
      description: Is this related to a problem? Describe it
      placeholder: "I'm always frustrated when..."
    validations:
      required: true

  - type: textarea
    id: solution
    attributes:
      label: Proposed Solution
      description: Describe the solution you'd like
      placeholder: "It would be great if..."
    validations:
      required: true

  - type: textarea
    id: alternatives
    attributes:
      label: Alternatives Considered
      description: Describe alternative solutions or features
      placeholder: "Other options could be..."

  - type: textarea
    id: context
    attributes:
      label: Additional Context
      description: Any other context?
      placeholder: "Add any other context here"

  - type: checkboxes
    id: related_features
    attributes:
      label: Related Features
      options:
        - label: User authentication
        - label: Document templates
        - label: Team collaboration
        - label: Analytics
        - label: Mobile app
        - label: Other
