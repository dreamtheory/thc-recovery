import {defineField, defineType} from 'sanity'

/** A phone number shown to visitors, plus the dialable form for tel: links. */
export const phone = defineType({
  name: 'phone',
  title: 'Phone number',
  type: 'object',
  fields: [
    defineField({
      name: 'display',
      title: 'Displayed number',
      type: 'string',
      description: 'As visitors should read it, e.g. 818-538-3060',
      validation: (rule) => rule.required(),
    }),
    defineField({
      name: 'dial',
      title: 'Dialable number',
      type: 'string',
      description: 'E.164 format used for the tel: link, e.g. +18185383060',
      validation: (rule) =>
        rule.required().regex(/^\+[1-9]\d{6,14}$/, {name: 'E.164 phone number'}),
    }),
  ],
  options: {columns: 2},
  preview: {select: {title: 'display', subtitle: 'dial'}},
})
