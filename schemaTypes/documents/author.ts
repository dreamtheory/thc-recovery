import {defineField, defineType} from 'sanity'
import {UserIcon} from '@sanity/icons/User'

export const author = defineType({
  name: 'author',
  type: 'document',
  icon: UserIcon,
  fields: [
    defineField({name: 'name', type: 'string', validation: (rule) => rule.required()}),
    defineField({name: 'slug', type: 'slug', options: {source: 'name'}}),
    defineField({
      name: 'credentials',
      type: 'string',
      description: 'As licensed, e.g. "MD" or "LICSW"',
    }),
    defineField({name: 'role', type: 'string', description: 'e.g. "Chief Medical Officer"'}),
    defineField({
      name: 'photo',
      type: 'image',
      options: {hotspot: true},
      fields: [defineField({name: 'alt', title: 'Alternative text', type: 'string'})],
    }),
    defineField({name: 'bio', type: 'text', rows: 4}),
  ],
  preview: {select: {title: 'name', subtitle: 'role', media: 'photo'}},
})
