import {defineField, defineType} from 'sanity'
import {ImageIcon} from '@sanity/icons/Image'

/** An image that always carries alt text, with an optional caption. */
export const accessibleImage = defineType({
  name: 'accessibleImage',
  title: 'Image',
  type: 'image',
  icon: ImageIcon,
  options: {hotspot: true},
  fields: [
    defineField({
      name: 'alt',
      title: 'Alternative text',
      type: 'string',
      description:
        'Describe the image for people using screen readers. Leave empty only if the image is purely decorative.',
      validation: (rule) =>
        rule.custom((alt, context) => {
          const parent = context.parent as {asset?: unknown; decorative?: boolean} | undefined
          if (parent?.asset && !parent?.decorative && !alt) return 'Alt text is required, or mark the image as decorative'
          return true
        }),
    }),
    defineField({
      name: 'decorative',
      type: 'boolean',
      description: 'Decorative images are hidden from screen readers (empty alt).',
      initialValue: false,
    }),
    defineField({
      name: 'caption',
      type: 'string',
    }),
  ],
})
