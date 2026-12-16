import {defineField, defineType} from 'sanity'

/**
 * Section headings on the homepage are two-tone: the first part in ink and an
 * accent part in the brand moss/sage colour, over a large pale background word.
 */
export const sectionHeading = defineType({
  name: 'sectionHeading',
  title: 'Section heading',
  type: 'object',
  options: {collapsible: false},
  fields: [
    defineField({
      name: 'backgroundWord',
      type: 'string',
      description: 'The oversized pale word behind the section, e.g. "care". Decorative, hidden from screen readers.',
    }),
    defineField({
      name: 'heading',
      type: 'string',
      description: 'First part of the heading, e.g. "Inpatient and day programs,"',
      validation: (rule) => rule.required(),
    }),
    defineField({
      name: 'accent',
      title: 'Accent part',
      type: 'string',
      description: 'Second part, shown in the accent colour, e.g. "for adults and teens."',
    }),
    defineField({
      name: 'intro',
      type: 'text',
      rows: 3,
    }),
  ],
  preview: {
    select: {heading: 'heading', accent: 'accent'},
    prepare: ({heading, accent}) => ({title: [heading, accent].filter(Boolean).join(' ')}),
  },
})
