import {defineArrayMember, defineField, defineType} from 'sanity'
import {CogIcon} from '@sanity/icons/Cog'

export const siteSettings = defineType({
  name: 'siteSettings',
  title: 'Site settings',
  type: 'document',
  icon: CogIcon,
  groups: [
    {name: 'contact', title: 'Contact', default: true},
    {name: 'licensing', title: 'Licensing'},
    {name: 'insurance', title: 'Insurance'},
    {name: 'brand', title: 'Logos'},
    {name: 'footer', title: 'Footer'},
  ],
  fields: [
    defineField({name: 'siteName', type: 'string', group: 'contact', initialValue: 'The Healthier Choice Recovery', validation: (rule) => rule.required()}),
    defineField({name: 'shortName', type: 'string', group: 'contact', initialValue: 'THC Recovery'}),
    defineField({
      name: 'admissionsPhone',
      type: 'phone',
      group: 'contact',
      description: 'Used in the top bar, header, hero, closing section and footer.',
      validation: (rule) => rule.required(),
    }),
    defineField({name: 'altPhone', title: 'Second number', type: 'phone', group: 'contact', description: 'e.g. 888-THC-1420'}),
    defineField({name: 'admissionsNote', type: 'string', group: 'contact', description: 'Shown next to the number in the top bar, e.g. "open 24/7, free and confidential"'}),
    defineField({name: 'locationsLine', type: 'string', group: 'contact', description: 'Right side of the top bar, e.g. "Sherman Oaks · serving Los Angeles"'}),
    defineField({
      name: 'address',
      type: 'object',
      group: 'contact',
      fields: [
        defineField({name: 'street', type: 'string'}),
        defineField({name: 'city', type: 'string'}),
        defineField({name: 'state', type: 'string'}),
        defineField({name: 'postalCode', type: 'string'}),
        defineField({name: 'directionsUrl', type: 'url'}),
      ],
    }),
    defineField({name: 'instagram', type: 'url', group: 'contact'}),

    defineField({name: 'dhcsLicense', title: 'DHCS license number', type: 'string', group: 'licensing'}),
    defineField({name: 'dhcsExpires', title: 'DHCS license expires', type: 'date', group: 'licensing'}),
    defineField({name: 'npi', title: 'NPI', type: 'string', group: 'licensing'}),
    defineField({
      name: 'jointCommission',
      title: 'Accredited by The Joint Commission',
      type: 'boolean',
      group: 'licensing',
      description: 'Only turn on if the accreditation is current.',
    }),

    defineField({name: 'insurers', title: 'Plans we work with', type: 'array', group: 'insurance', of: [defineArrayMember({type: 'string'})]}),
    defineField({name: 'notAccepted', title: 'Not accepted', type: 'array', group: 'insurance', of: [defineArrayMember({type: 'string'})]}),

    defineField({name: 'logoMark', title: 'Sprout mark', type: 'image', group: 'brand'}),
    defineField({name: 'logoMarkLight', title: 'Sprout mark, for dark backgrounds', type: 'image', group: 'brand'}),
    defineField({name: 'logoFull', title: 'Full logo (if replacing the text wordmark)', type: 'image', group: 'brand'}),

    defineField({name: 'disclaimer', title: 'Emergency disclaimer', type: 'text', rows: 3, group: 'footer'}),
    defineField({name: 'legalLinks', type: 'array', group: 'footer', of: [defineArrayMember({type: 'link'})]}),
  ],
  preview: {prepare: () => ({title: 'Site settings'})},
})
