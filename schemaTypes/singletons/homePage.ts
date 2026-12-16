import {defineArrayMember, defineField, defineType} from 'sanity'
import {HomeIcon} from '@sanity/icons/Home'

/**
 * Every section of the homepage, in page order. The static homepage (site/index.html) is built
 * from the same content in sitegen/home.py; sitegen/home.json is this document, ready to import.
 */

const heading = [
  defineField({name: 'heading', type: 'string'}),
  defineField({name: 'headingAccent', type: 'string', description: 'Shown in color after the heading'}),
]

const titledText = defineArrayMember({
  name: 'titledText',
  type: 'object',
  fields: [defineField({name: 'title', type: 'string'}), defineField({name: 'text', type: 'text', rows: 2})],
  preview: {select: {title: 'title', subtitle: 'text'}},
})

export const homePage = defineType({
  name: 'homePage',
  title: 'Homepage',
  type: 'document',
  icon: HomeIcon,
  groups: [
    {name: 'top', title: 'Hero and about', default: true},
    {name: 'care', title: 'Programs and admissions'},
    {name: 'more', title: 'Insurance, location, questions'},
    {name: 'seo', title: 'SEO'},
  ],
  fields: [
    defineField({
      name: 'hero',
      type: 'object',
      group: 'top',
      fields: [
        defineField({name: 'kicker', type: 'string'}),
        defineField({name: 'headingLine1', type: 'string'}),
        defineField({name: 'headingLine2', type: 'string'}),
        defineField({name: 'headingAccent', type: 'string', description: 'Last word of the headline, in sun yellow'}),
        defineField({name: 'lead', type: 'text', rows: 3}),
        defineField({name: 'chooserQuestion', type: 'string'}),
        defineField({
          name: 'chooser',
          title: 'Chooser options',
          type: 'array',
          validation: (r) => r.max(4),
          of: [
            defineArrayMember({
              name: 'chooserOption',
              type: 'object',
              fields: [
                defineField({name: 'label', type: 'string', description: 'Small text, e.g. "For myself"'}),
                defineField({name: 'title', type: 'string'}),
                defineField({name: 'detail', type: 'string'}),
                defineField({name: 'href', type: 'string', description: 'A page path, e.g. admissions/, or #start'}),
              ],
              preview: {select: {title: 'title', subtitle: 'label'}},
            }),
          ],
        }),
      ],
    }),
    defineField({
      name: 'about',
      type: 'object',
      group: 'top',
      fields: [
        ...heading,
        defineField({name: 'lead', type: 'text', rows: 2}),
        defineField({name: 'featureTitle', type: 'string'}),
        defineField({name: 'featureText', type: 'text', rows: 3}),
        defineField({name: 'cards', type: 'array', of: [titledText], validation: (r) => r.max(2)}),
        defineField({name: 'howTitle', type: 'string'}),
        defineField({name: 'how', title: 'How care works (4 steps)', type: 'array', of: [titledText], validation: (r) => r.max(4)}),
      ],
    }),
    defineField({
      name: 'everyStep',
      title: 'Every step counts',
      type: 'object',
      group: 'top',
      fields: [...heading, defineField({name: 'steps', type: 'array', of: [titledText], validation: (r) => r.length(4).warning('The sprout grows in four stages')})],
    }),
    defineField({
      name: 'programs',
      type: 'object',
      group: 'care',
      fields: [
        ...heading,
        defineField({name: 'lead', type: 'text', rows: 2}),
        defineField({
          name: 'items',
          type: 'array',
          of: [
            defineArrayMember({
              name: 'homeProgram',
              type: 'object',
              fields: [
                defineField({name: 'keyFact', type: 'string', description: 'Large label, e.g. PHP'}),
                defineField({name: 'name', type: 'string'}),
                defineField({name: 'subtitle', type: 'string'}),
                defineField({name: 'heading', type: 'string'}),
                defineField({name: 'description', type: 'text', rows: 2}),
                defineField({name: 'points', type: 'array', of: [defineArrayMember({type: 'string'})], validation: (r) => r.max(3)}),
                defineField({name: 'pagePath', type: 'string'}),
              ],
              preview: {select: {title: 'name', subtitle: 'keyFact'}},
            }),
          ],
        }),
      ],
    }),
    defineField({
      name: 'admissions',
      type: 'object',
      group: 'care',
      fields: [...heading, defineField({name: 'lead', type: 'text', rows: 2}), defineField({name: 'steps', type: 'array', of: [titledText]})],
    }),
    defineField({
      name: 'insurance',
      type: 'object',
      group: 'more',
      description: 'The plan tiles come from Site settings → Insurance.',
      fields: [...heading, defineField({name: 'lead', type: 'text', rows: 2}), defineField({name: 'note', type: 'string'})],
    }),
    defineField({name: 'location', type: 'object', group: 'more', fields: [...heading, defineField({name: 'lead', type: 'text', rows: 2})]}),
    defineField({
      name: 'questions',
      type: 'object',
      group: 'more',
      fields: [
        ...heading,
        defineField({
          name: 'items',
          type: 'array',
          of: [
            defineArrayMember({
              name: 'homeFaq',
              type: 'object',
              fields: [
                defineField({name: 'category', type: 'string'}),
                defineField({name: 'question', type: 'string'}),
                defineField({name: 'shortAnswer', type: 'string'}),
                defineField({name: 'answer', type: 'text', rows: 3}),
                defineField({name: 'linkLabel', type: 'string'}),
                defineField({name: 'linkHref', type: 'string'}),
              ],
              preview: {select: {title: 'question', subtitle: 'category'}},
            }),
          ],
        }),
      ],
    }),
    defineField({name: 'start', title: 'Not sure where to start', type: 'object', group: 'more', fields: [...heading, defineField({name: 'lead', type: 'text', rows: 2})]}),
    defineField({name: 'closing', title: 'Closing call band', type: 'object', group: 'more', fields: [defineField({name: 'label', type: 'string'}), defineField({name: 'line', type: 'string'})]}),
    defineField({
      name: 'seo',
      type: 'object',
      group: 'seo',
      fields: [defineField({name: 'title', type: 'string'}), defineField({name: 'description', type: 'text', rows: 3, validation: (r) => r.max(300)})],
    }),
  ],
  preview: {prepare: () => ({title: 'Homepage'})},
})
