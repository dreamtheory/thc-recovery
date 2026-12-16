import {defineArrayMember, defineField, defineType} from 'sanity'
import {DocumentTextIcon} from '@sanity/icons/DocumentText'

/**
 * An inner page of the website (About, a program, a condition, Admissions, Contact…).
 * The static pages in site/ are built from the same content (sitegen/content.py).
 * `slug` is the page's path without slashes, e.g. "our-programs/inpatient".
 */

const SECTION_KINDS = [
  {title: 'Text', value: 'text'},
  {title: 'Bulleted list', value: 'list'},
  {title: 'Cards', value: 'cards'},
  {title: 'Tags (insurers, conditions)', value: 'chips'},
  {title: 'Numbered steps (dark band)', value: 'steps'},
  {title: 'Picture and text', value: 'split'},
  {title: 'Links to other pages', value: 'links'},
  {title: 'Program cards', value: 'programs'},
  {title: 'Info boxes', value: 'info'},
  {title: 'Addictions index (search + filters)', value: 'conditions'},
  {title: 'Location card', value: 'campus'},
  {title: 'Insurance check form', value: 'insurance'},
  {title: 'Contact form', value: 'contact'},
  {title: 'Self-check questionnaire (PHQ-9, GAD-7, AUDIT-C, CAGE-AID)', value: 'selfcheck'},
  {title: 'Signs checklist (items + result cards)', value: 'signs'},
  {title: 'Level-of-care finder', value: 'finder'},
  {title: 'Tabs (one card per tab)', value: 'tabs'},
  {title: 'Daily schedule (one card per part of the day)', value: 'schedule'},
  {title: 'Checklist (one card per group, one item per line)', value: 'checklist'},
  {title: 'Safety plan worksheet', value: 'safetyplan'},
]

export const page = defineType({
  name: 'page',
  title: 'Page',
  type: 'document',
  icon: DocumentTextIcon,
  groups: [
    {name: 'main', title: 'Page', default: true},
    {name: 'content', title: 'Sections'},
    {name: 'seo', title: 'SEO'},
  ],
  fields: [
    defineField({name: 'title', type: 'string', group: 'main', validation: (r) => r.required()}),
    defineField({name: 'navLabel', title: 'Menu label', type: 'string', group: 'main', description: 'Short name used in the menu and breadcrumbs'}),
    defineField({
      name: 'slug',
      title: 'Path',
      type: 'slug',
      group: 'main',
      description: 'e.g. partial-hospitalization-program (the page lives at /partial-hospitalization-program/)',
      validation: (r) => r.required(),
    }),
    defineField({
      name: 'section',
      type: 'string',
      group: 'main',
      options: {list: ['About', 'Programs', 'Therapies', 'Addictions', 'Areas served', 'Get help']},
      validation: (r) => r.required(),
    }),
    defineField({
      name: 'group',
      type: 'string',
      group: 'main',
      description: 'Where the page appears in the menu',
      options: {list: ['Levels of care', 'Support', 'Therapies', 'Substances', 'Opioids', 'Prescription drugs', 'Stimulants', 'Other', 'Areas served']},
    }),
    defineField({name: 'summary', type: 'text', rows: 2, group: 'main', description: 'One line, shown on cards and in the menu', validation: (r) => r.max(200)}),
    defineField({name: 'keyFact', type: 'string', group: 'main', description: 'Large label on cards, e.g. "PHP", "IOP", "Alcohol"', validation: (r) => r.max(10)}),
    defineField({
      name: 'hero',
      type: 'object',
      group: 'main',
      fields: [
        defineField({name: 'kicker', type: 'string'}),
        defineField({name: 'heading', type: 'string', description: 'First part of the headline, in white'}),
        defineField({name: 'headingAccent', type: 'string', description: 'Second part, in sun yellow'}),
        defineField({name: 'lead', type: 'text', rows: 3}),
        defineField({name: 'image', type: 'accessibleImage'}),
        defineField({name: 'imageName', type: 'string', description: 'File in site/img used by the static build. Empty = a drawn scene.', readOnly: true}),
        defineField({name: 'sceneMood', title: 'Drawn scene', type: 'string', options: {list: ['dawn', 'day', 'dusk'], layout: 'radio', direction: 'horizontal'}, description: 'Colors of the drawn hills when there is no photo'}),
        defineField({name: 'imageAlt', type: 'string'}),
        defineField({name: 'ghostWord', type: 'string', description: 'The large pale word behind the hero'}),
      ],
    }),
    defineField({
      name: 'facts',
      title: 'Key facts',
      type: 'array',
      group: 'main',
      description: 'The white fact strip under the hero. Only true, specific facts.',
      validation: (r) => r.max(4),
      of: [
        defineArrayMember({
          name: 'fact',
          type: 'object',
          fields: [defineField({name: 'label', type: 'string'}), defineField({name: 'value', type: 'string'})],
          preview: {select: {title: 'value', subtitle: 'label'}},
        }),
      ],
    }),
    defineField({
      name: 'sections',
      type: 'array',
      group: 'content',
      of: [
        defineArrayMember({
          name: 'pageSection',
          title: 'Section',
          type: 'object',
          fields: [
            defineField({name: 'kind', type: 'string', options: {list: SECTION_KINDS}, initialValue: 'text'}),
            defineField({name: 'heading', type: 'string'}),
            defineField({name: 'headingAccent', type: 'string', description: 'Shown in green after the heading'}),
            defineField({name: 'background', type: 'string', options: {list: ['white', 'mist', 'navy'], layout: 'radio', direction: 'horizontal'}, initialValue: 'white'}),
            defineField({name: 'intro', type: 'text', rows: 2}),
            defineField({name: 'body', type: 'text', rows: 6, description: 'Paragraphs separated by a blank line'}),
            defineField({name: 'items', type: 'array', of: [defineArrayMember({type: 'string'})], description: 'List or tag items'}),
            defineField({
              name: 'cards',
              type: 'array',
              description: 'Cards, steps, info boxes or downloads',
              of: [
                defineArrayMember({
                  name: 'pageCard',
                  type: 'object',
                  fields: [
                    defineField({name: 'label', type: 'string', description: 'Small label, e.g. the time of day in a schedule'}),
                    defineField({name: 'title', type: 'string'}),
                    defineField({name: 'text', type: 'text', rows: 3}),
                    defineField({name: 'url', type: 'url', validation: (r) => r.uri({allowRelative: true})}),
                  ],
                }),
              ],
            }),
            defineField({name: 'pagePaths', title: 'Linked pages (paths)', type: 'array', of: [defineArrayMember({type: 'string'})]}),
            defineField({name: 'image', type: 'accessibleImage'}),
            defineField({name: 'imageName', type: 'string', readOnly: true}),
            defineField({name: 'link', type: 'link'}),
            defineField({
              name: 'tool',
              type: 'string',
              description: 'Self-check sections only',
              options: {list: [{title: 'PHQ-9 (depression)', value: 'phq9'}, {title: 'GAD-7 (anxiety)', value: 'gad7'}, {title: 'AUDIT-C (alcohol)', value: 'auditc'}, {title: 'CAGE-AID (substance use)', value: 'cageaid'}]},
            }),
            defineField({name: 'note', type: 'string', description: 'Small print under an interactive section'}),
          ],
          preview: {select: {title: 'heading', subtitle: 'kind'}},
        }),
      ],
    }),
    defineField({
      name: 'faqs',
      title: 'Questions',
      type: 'array',
      group: 'content',
      of: [
        defineArrayMember({
          name: 'pageFaq',
          type: 'object',
          fields: [defineField({name: 'question', type: 'string'}), defineField({name: 'answer', type: 'text', rows: 3})],
          preview: {select: {title: 'question'}},
        }),
      ],
    }),
    defineField({name: 'clinicalPage', title: 'Clinical page', type: 'boolean', group: 'content', description: 'Shows the clinical review line and medical page markup'}),
    defineField({name: 'reviewedBy', title: 'Clinically reviewed by', type: 'string', group: 'content', description: 'Name and credentials, e.g. "Jane Doe, MD". Leave empty until a clinician has reviewed the page.'}),
    defineField({name: 'reviewedOn', title: 'Review date', type: 'date', group: 'content'}),
    defineField({name: 'crisisBar', title: 'Show 988 crisis bar', type: 'boolean', group: 'content'}),
    defineField({name: 'filterTags', title: 'Filter tags', type: 'string', group: 'content', description: 'Addictions only: space-separated tags for the addictions filter (alcohol opioids stimulants sedatives other)'}),
    defineField({
      name: 'sources',
      type: 'array',
      group: 'content',
      description: 'Public sources the page cites (NIDA, SAMHSA, CDC and similar)',
      of: [
        defineArrayMember({
          name: 'source',
          type: 'object',
          fields: [defineField({name: 'label', type: 'string'}), defineField({name: 'url', type: 'url'})],
          preview: {select: {title: 'label', subtitle: 'url'}},
        }),
      ],
    }),
    defineField({name: 'relatedPaths', title: 'Keep reading (paths)', type: 'array', group: 'content', of: [defineArrayMember({type: 'string'})], validation: (r) => r.max(3)}),
    defineField({
      name: 'seo',
      type: 'object',
      group: 'seo',
      fields: [defineField({name: 'title', type: 'string'}), defineField({name: 'description', type: 'text', rows: 3, validation: (r) => r.max(300)})],
    }),
  ],
  preview: {select: {title: 'title', subtitle: 'slug.current'}},
})
