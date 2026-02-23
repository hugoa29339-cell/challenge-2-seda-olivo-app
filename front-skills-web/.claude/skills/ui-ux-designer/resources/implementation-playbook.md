# UI/UX Designer Implementation Playbook

This playbook provides detailed examples and actionable steps for common UI/UX designer workflows.

## 1. Design System Foundation (Atomic Design)

### Step 1: Define Atoms (Core Tokens)
- **Colors**: `primary-600`, `neutral-900`, etc.
- **Typography**: `font-sans`, `font-serif`, `text-base`, `leading-relaxed`.
- **Spacing**: `space-1 (4px)`, `space-4 (16px)`.

### Step 2: Build Molecules
- Combine atoms into a simple component (e.g., a button with text and icon).

### Step 3: Create Organisms
- Complex components like a navigation bar or a card group.

## 2. Accessibility Checklist (WCAG 2.1 AA)

- [ ] **Contrast**: Check color contrast ratios (4.5:1 for body text).
- [ ] **Focus States**: Ensure all interactive elements have visible focus rings.
- [ ] **Keyboard Nav**: Verify tab order is logical and predictable.
- [ ] **Alt text**: Provide meaningful descriptions for all images.
- [ ] **ARIA**: Use proper aria-labels for utility-only elements.

## 3. User Journey Mapping Template

1. **Persona**: Who is the user?
2. **Scenario**: What are they trying to achieve?
3. **Discovery**: How do they find the solution?
4. **Action**: Steps taken to reach the goal.
5. **Pain Points**: Friction encountered during the process.
6. **Emotional State**: How they feel at each stage.

## 4. Design-to-Development Handoff

- Provide design tokens in a format devs can use (JSON, CSS Variables).
- Include documentation for component states (hover, focus, disabled, active).
- Define responsive breakpoints clearly.
- Export all assets (SVG icons, optimized images).
