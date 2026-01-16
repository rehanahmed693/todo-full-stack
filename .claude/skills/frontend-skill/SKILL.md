---
name: frontend-layout-components
description: Build modern frontend pages, reusable components, and layouts with proper styling and responsive design.
---

# Frontend Pages & Components Skill

## Instructions

1. **Page Layouts**
   - Create sections with semantic HTML (`header`, `main`, `section`, `footer`)
   - Use CSS Grid or Flexbox for responsive layouts
   - Maintain consistent spacing and alignment

2. **Components**
   - Design reusable components (buttons, cards, modals, forms)
   - Make components responsive and accessible (ARIA labels, keyboard navigation)
   - Keep CSS modular (BEM, Tailwind, or CSS modules)

3. **Styling**
   - Use consistent color palettes and typography
   - Apply hover/focus states for interactivity
   - Include shadows, gradients, or subtle animations for depth

4. **Responsive Design**
   - Mobile-first approach
   - Breakpoints: small (<640px), medium (641–1024px), large (>1024px)
   - Test layouts on multiple screen sizes

5. **Best Practices**
   - Semantic HTML for accessibility
   - Minimal and reusable CSS
   - Optimize images and assets
   - Keep components loosely coupled for scalability

## Example Component Structure

```html
<section class="page-section">
  <div class="container grid gap-6 md:grid-cols-2">
    <div class="text-content">
      <h2 class="section-title">Section Title</h2>
      <p class="section-description">Some descriptive text for this section.</p>
      <button class="primary-button">Action</button>
    </div>
    <div class="image-content">
      <img src="image.jpg" alt="Descriptive alt text" class="rounded shadow-md">
    </div>
  </div>
</section>
