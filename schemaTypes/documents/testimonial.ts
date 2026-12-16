import {defineField, defineType} from 'sanity'
import {CommentIcon} from '@sanity/icons/Comment'

export const testimonial = defineType({
  name: 'testimonial',
  type: 'document',
  icon: CommentIcon,
  fields: [
    defineField({
      name: 'quote',
      type: 'text',
      rows: 4,
      description: 'Verbatim, without quotation marks. Only publish testimonials you have written permission to use, and never anything that identifies a client.',
      validation: (rule) => rule.required(),
    }),
    defineField({
      name: 'attribution',
      type: 'string',
      initialValue: 'THC Recovery client',
    }),
    defineField({
      name: 'programPath',
      title: 'Program',
      type: 'string',
      description: 'Optional: the program page this person attended, e.g. intensive-outpatient-program',
    }),
    defineField({
      name: 'length',
      type: 'string',
      description: 'Long quotes rotate in the featured slider; short ones scroll in the review rows.',
      options: {
        list: [
          {title: 'Featured (long)', value: 'featured'},
          {title: 'Short', value: 'short'},
        ],
        layout: 'radio',
      },
      initialValue: 'featured',
      validation: (rule) => rule.required(),
    }),
    defineField({
      name: 'source',
      type: 'url',
      description: 'Where it was first published, e.g. a Google review link',
    }),
  ],
  preview: {
    select: {quote: 'quote', length: 'length'},
    prepare: ({quote, length}) => ({
      title: quote ? `“${quote.slice(0, 70)}${quote.length > 70 ? '…' : ''}”` : 'Testimonial',
      subtitle: length === 'short' ? 'Short' : 'Featured',
    }),
  },
})
